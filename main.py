import os, sys
from bisect import bisect_left as b

IN = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)

for name in sorted(os.listdir(IN)):
    d = open(os.path.join(IN, name), "rb").read().split()
    i = 0
    t = int(d[i]); i += 1
    o = []
    for _ in range(t):
        n = int(d[i]); i += 1
        a = []
        for x in map(int, d[i:i + n]):
            j = b(a, x)
            if j == len(a): a.append(x)
            else: a[j] = x
        i += n
        o.append(str(len(a)))
    out = os.path.join(OUT, os.path.splitext(name)[0] + ".out")
    open(out, "w").write("\n".join(o) + "\n")
    print(name, len(d), "->", out, o)
