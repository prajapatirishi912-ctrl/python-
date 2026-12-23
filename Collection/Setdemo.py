# s = {10,20,30,40,50,50,True,1,0,False}
# print(s)
# print(type(s))

# if 1000 in s:
#     print(10)
# else:
#     print("not found")

s = {"python","java","php"}
# s.add(1000)
# print(s)


# s.remove("jav1")
# s.discard("java1")
# s.pop()
# s.clear()
# del s
# print(s)

# for i in s:
#     print(i)
    
    
    
a = {10,20,30,40,50}
b = {40,50,60,70,80}


# a.update(b)
# c = a.union(b)
# c = a|b
# print(c)


# a.intersection_update(b)
# c = a.intersection(b)
# c = a&b
# print(c)

# a.difference_update(b)
# c  =a.difference(b)
# c = b-a
# print(c)

# a.symmetric_difference_update(b)
# c  =a.symmetric_difference(b)
# c = a^b
# print(c)


# f = frozenset({10,20,30,40,50})
# print(f)
# print(type(f))


a = {10,20,30,40,50}
b = {100,200}
# print(b.issubset(a))
# print(a.issuperset(b))
print(a.isdisjoint(b))