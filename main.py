num = int(input("Enter a number: "))
text = str(num)
add = 0
pos = 1
for ch in text:
    add = add + int(ch) ** pos
    pos = pos + 1

if add == num:
    print("Disarium number")
else:
    print("Not a Disarium number")


