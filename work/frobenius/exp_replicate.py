"""Replicate the most deviant feature from exp_features.py (sum of Jacobi symbols, r=8, a=1) on 12000 fresh samples/class."""
import random, sys
sys.argv = ["x", "0", "/dev/null"]
exec(open("exp_features.py").read().split("M = int(sys.argv[1])")[0])
random.seed(77)
def feat(N, r=8, a=1):
    return sum(int(jacobi_symbol(c, N)) for c in aks_defect([a, 1] + [0]*(r-2), N, r))
M = 12000
d = {k: [feat(sample(k)) for _ in range(M)] for k in (2, 3, 4)}
print("AUC 2v3", round(auc(d[2], d[3]), 4), "AUC 2v4", round(auc(d[2], d[4]), 4), "means", {k: round(sum(v)/M, 3) for k, v in d.items()})
