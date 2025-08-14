mylist = [3,12,0,6,35,13]
lol = len(mylist)

for i in range(lol):
    key = mylist[i]
    j = i-1
    while j >= 0 and key < mylist[j]:
        mylist[j+1] = mylist[j]
        j = j-1
        print(mylist)
    mylist[j+1] = key
    print(mylist)
    