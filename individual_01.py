from string import ascii_lowercase

universe = set(ascii_lowercase)

A = set("bfgmo")
B = set("bghlu")
C = set("efm")
D = set("eglpquv")

assert A.issubset(universe), "Множество A не входит в универсальное"
assert B.issubset(universe), "Множество B не входит в универсальное"
assert C.issubset(universe), "Множество C не входит в универсальное"
assert D.issubset(universe), "Множество D не входит в универсальное"

X = (A & C) | B
Y = (A - B) | (C - D)

print(f"X: {', '.join(sorted(X))}")
print(f"Y: {', '.join(sorted(Y))}")