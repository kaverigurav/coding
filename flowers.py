flowers=["lilly","rose","jasmine"]
print("list elements")
print(flowers)
print(len (flowers))
print("data type")
print(type(flowers))
print("adding at End\n")
flowers.append("Lotus")
print(flowers)

flowers.insert(2,"sunflower")
print(flowers)
flowers.insert(3,"hibiscus")

var=flowers.copy()
print(var)
var.clear()

flowers.sort()
print(flowers)
for i in flowers:
 print(i)
price=[20,30,40,60,100]
print(price)
Newlist=flowers+price
print(Newlist)
Newlist.remove("rose")
Newlist.pop(1)
print(Newlist[3:5])

