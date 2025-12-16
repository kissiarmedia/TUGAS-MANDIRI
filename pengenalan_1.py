a = 3
b = 4
c = a+b
print("nilai c = ", c)
#print(f"nilai c = {c}")

d = [i*4 for i in range (1,5)]

e = []
for i in range(1,5):
    e.append(i*4)

print(e)

for i in range(1,5):
    if d[i-1] < 4:
        print("var d[i] =", d[i-1],
 "kecil < 4 ")
    else:
        print("var d[i]=", d[i-1],
 "besar < 4")