"""Why the contrasts keep their ApproxRatio at eps = 0.1 and the refinements do not (user question, 2026-11-30).

Part 1: per-pair table (PEEQ, NonPrivPEEQ, SingleStage, Random, view-stage overlap, output sizes) from results_all,
the kind gap and a permutation test of the kind labels within each dataset.  Part 2: regressions of the view-stage
overlap, the PEEQ ratio and the cost of privacy at eps = 0.1 on the kind and the output size |Q1(D)|+|Q2(D)|, and the
same by bins of output size.  Writes docs/reviews/eps_kind_pairs.csv.

Usage: python scripts/eps_kind_analysis.py
"""
import pandas as pd, numpy as np
R = "results_all/rescored/"
e2 = pd.read_csv(R+"e2.csv"); b1 = pd.read_csv(R+"e2_b1.csv"); c = pd.read_csv(R+"e8_competitors.csv")
rn = pd.read_csv(R+"review_numbers.csv").set_index("pair"); bf = pd.read_csv(R+"bf.csv").set_index("pair")
vs = pd.read_csv("results_all/e3/raw/view_stage.csv", usecols=["pair","kind","dataset","eps_P","overlap"])
pp = lambda d, cond, col="ratio_BF": d[cond].groupby("pair")[col].mean()
T = pd.DataFrame({
 "kind": bf.kind, "ds": bf.dataset,
 "peeq01": pp(e2, np.isclose(e2.epsilon,0.1)), "peeq02": pp(e2, np.isclose(e2.epsilon,0.2)), "peeq1": pp(e2, np.isclose(e2.epsilon,1)),
 "np01": pp(b1, np.isclose(b1.value,0.1)), "np1": pp(b1, np.isclose(b1.value,1)),
 "ss01": pp(c, (c.method=="SingleStage")&np.isclose(c.epsilon,0.1)), "ss1": pp(c, (c.method=="SingleStage")&np.isclose(c.epsilon,1)),
 "rand": pp(c, (c.method=="Random")&np.isclose(c.epsilon,1)),
 "F_BF": bf.F_BF, "besthd": rn.best_hd_top_tau, "q1": rn.q1, "q2": rn.q2, "sym": rn.sym_diff, "N": rn.N,
})
print("eps_P values:", sorted(vs.eps_P.unique()))
for e in sorted(vs.eps_P.unique()):
    T[f"vs{e}"] = vs[np.isclose(vs.eps_P, e)].groupby("pair").overlap.mean()
T = T.dropna(subset=["peeq01"])
pd.set_option("display.width", 220)
cols = ["peeq01","peeq02","peeq1","np01","ss01","ss1","rand","F_BF","besthd"] + [c for c in T if c.startswith("vs")]
print(T.groupby("kind")[cols].mean().round(3).T.to_string())
print("\nmedians"); print(T.groupby("kind")[["peeq01","peeq1","F_BF","besthd","sym"]].median().round(2).to_string())
r, k = T[T.kind=="refinement"], T[T.kind=="contrast"]
# stratified permutation within dataset
rng = np.random.default_rng(0); obs = k.peeq01.mean() - r.peeq01.mean(); cnt = 0
for _ in range(20000):
    lab = T.groupby("ds").kind.transform(lambda s: rng.permutation(s.values))
    d = T.peeq01[lab=="contrast"].mean() - T.peeq01[lab=="refinement"].mean()
    cnt += d >= obs
print("stratified permutation p (diff %.3f):" % obs, (cnt+1)/20001)
print("\nshare of pairs with peeq01 < 0.5:", T.groupby("kind").peeq01.apply(lambda s: (s<0.5).mean()).round(2).to_dict())
for kk, g in T.groupby("kind"):
    print(kk, "spearman peeq01~besthd", round(g.peeq01.rank().corr(g.besthd.rank()),2), " ~F_BF", round(g.peeq01.rank().corr(g.F_BF.rank()),2), " ~rand", round(g.peeq01.rank().corr(g.rand.rank()),2))
T["lbest"] = np.log(T.besthd); T["lF"] = np.log(T.F_BF)
def ols(y, X):
    X = np.column_stack([np.ones(len(y))] + X); b, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ b; n, p = X.shape; s2 = res @ res / (n - p); se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    return b, se, 1 - res @ res / ((y - y.mean()) @ (y - y.mean()))
y = T.peeq01.values; isc = (T.kind == "contrast").astype(float).values
dsd = pd.get_dummies(T.ds, drop_first=True).astype(float).values
for name, X in [("kind", [isc]), ("kind + log besthd", [isc, T.lbest.values]), ("kind + log besthd + dataset", [isc, T.lbest.values] + list(dsd.T)),
                ("kind + SingleStage@0.1", [isc, T.ss01.values]), ("kind + log besthd + SingleStage@0.1", [isc, T.lbest.values, T.ss01.values])]:
    b, se, r2 = ols(y, X); print(f"{name:40s} contrast coef {b[1]:+.3f} (se {se[1]:.3f})  R2 {r2:.2f}")
T.round(3).to_csv("docs/reviews/eps_kind_pairs.csv")
print(T.sort_values("besthd")[["kind","ds","peeq01","peeq1","ss01","besthd","F_BF"]].round(2).to_string())

T = pd.read_csv("docs/reviews/eps_kind_pairs.csv", index_col=0)
T["size"] = T.q1 + T.q2                      # output tuples, the scale of Cov * N
T["size_eff"] = T["size"] * np.where(T.kind == "contrast", 2, 1)   # halved Use sensitivity = doubled signal-to-noise
T["isc"] = (T.kind == "contrast").astype(float)
def ols(y, cols):
    X = np.column_stack([np.ones(len(T))] + [T[c].values for c in cols]); yv = T[y].values
    b, *_ = np.linalg.lstsq(X, yv, rcond=None); res = yv - X @ b; n, p = X.shape
    se = np.sqrt(np.diag(res @ res / (n - p) * np.linalg.inv(X.T @ X))); r2 = 1 - res @ res / ((yv - yv.mean()) ** 2).sum()
    return dict(zip(["const"] + cols, zip(b.round(3), se.round(3)))), round(r2, 2)
T["lsize"], T["lsize_eff"], T["lbest"] = np.log10(T["size"]), np.log10(T.size_eff), np.log10(T.besthd)
for y in ["vs0.0333", "peeq01"]:
    print(f"\n== {y}")
    for cols in (["isc"], ["lsize"], ["isc", "lsize"], ["lsize_eff"], ["isc", "lsize_eff"], ["isc", "lsize_eff", "lbest"]):
        print(cols, ols(y, cols))
print("\nmedian output size (q1+q2) by kind:", T.groupby("kind")["size"].median().to_dict())
print("size range by kind:", T.groupby("kind")["size"].agg(["min", "max"]).to_dict())
T["sbin"] = pd.cut(T["size"], [0, 1e4, 3e4, 1e5, 1e7], labels=["<10k", "10k-30k", "30k-100k", ">100k"])
print("\npeeq01 by output size and kind (mean, number of pairs)")
print(T.groupby(["sbin", "kind"], observed=True).peeq01.agg(["mean", "count"]).round(2).unstack().to_string())
print("\nview-stage overlap at eps_P = 0.033 by output size and kind")
print(T.groupby(["sbin", "kind"], observed=True)["vs0.0333"].agg(["mean", "count"]).round(2).unstack().to_string())
print("\nrank correlation of peeq01 with log size, within kind:",
      {k: round(g.peeq01.rank().corr(g["size"].rank()), 2) for k, g in T.groupby("kind")})
T["cost01"] = T.peeq01 / T.np01
T["cost1"] = T.peeq1 / T.np1
for y in ["cost01", "np01", "cost1"]:
    print(f"\n== {y}: mean by kind", T.groupby("kind")[y].mean().round(3).to_dict())
    for cols in (["isc"], ["lsize_eff"], ["isc", "lsize_eff"], ["isc", "lsize_eff", "vs0.0333"]):
        print(cols, ols(y, cols))
print("\nby output size and kind: privacy cost at 0.1, NonPrivPEEQ at 0.1, SingleStage at 0.1, Random")
print(T.groupby(["sbin", "kind"], observed=True)[["cost01", "np01", "ss01", "rand"]].mean().round(2).unstack().to_string())
