f1 = open("sample.txt", "r")
f2 = open("destination.txt", "w")
f3 = open("destination.txt", "r")

lines = f1.readlines()

for i in range(len(lines)):
    if i % 2 == 0:
        f2.write(lines[i])
f2.close()
line = f3.readlines()
print("Odd lines copied successfully")
print("List of odd lines:")
print(line)

f1.close()
f3.close()

