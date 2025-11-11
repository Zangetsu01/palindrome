import sys

if len(sys.argv) == 4:
    p = float(sys.argv[1])
    r = float(sys.argv[2])
    t = float(sys.argv[3])
else:
    p = 0
    r = 0
    t = 0

si = (p * r * t) / 100
print("Simple Interest =", si)
