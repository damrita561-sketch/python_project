def check(s,t):
    return sorted(s) == sorted(t)
s = input("enter string :")
t = input("enter string :")
r = check(s,t)
print(r)