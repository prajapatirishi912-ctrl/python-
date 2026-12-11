# l = [10,20,30,40,40,"abc",45.56,True]
# print(l)
# print(len(l))
# print(type(l))
# k = list((10,20,30))
# print(k)

#access list
# k = [10,20,30,40,50,60,70,80,90]
# print(k[1])
# print(k[2:])
# print(k[:5])
# print(k[2:7])
# print(k[2:8:2])
# print(k[-1])
# print(k[-4:-1])
# print(k[::-1])



# change list
# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
# thislist[1]="xyz"   - it will replce
# thislist[1:3] = ["abc","xyz","pqr"]
# thislist.insert(1,"xyz")  - add at specific position
# thislist.append("xyz") - add at end of list
# print(thislist)

# a = [10,20,30]
# b = [40,50,60]
# a.extend(b)
# print(a)

#Remove list
# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
# thislist.remove("kiwi")
# print(thislist)
# thislist.pop(2)

# thislist.clear()
# del thislist
# print(thislist)

#loop list
sub = ["java","python","php","android","node"]

# for i in sub:
#     print(i)

# for i in range(len(sub)):
#     print(sub[i])

# i=0
# while i<len(sub):
#     print(sub[i])
#     i+=1


#List Comprehension
sub = ["java","python","php","android","node","php1"]
# k = []
# for i in sub:
#     if i.startswith("p"):
#         k.append(i)
# print(k)

# k = [i for i in sub if i.startswith("p")]
# k = [i for i in sub if 'a' in i]
# print(k)

#sort list
# l = [10,50,64,40,87,12,35,65]
# l.sort()
# l.sort(reverse=True)
# l.reverse()
# k = sorted(l)
# print(k)


#copy
# a = [10,20,30,40]
# b = a

# b = list(a)
# b = a.copy()
# b.append(1000)

# print(a)
# print(b)

# a = [10,20,30]
# b = [40,50,36]
# c = a+b
# print(c)


l =[10,45,65,89,454,65,41,45]
# print(min(l))
# print(max(l))
# print(l.count(45))
print(l.index(65))
