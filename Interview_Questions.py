
# input = ["Hai",100,30.55,"Hai", True, 100,30.55, 'hello',False,True,"hai",100,"Hai"]




# Remove Duplicate
def Remove_Duplicate(mystr):
    mylist=[]
    for each in mystr:
        if each not in mylist:
            # mylist.append(each)
            mylist.insert(len(mylist), each)
    return mylist

mystr=["Hai",100,30.55,"Hai", True, 100,30.55, 'hello',False,True,"hai",100,"Hai"]
ans=Remove_Duplicate(mystr)
print(ans)



