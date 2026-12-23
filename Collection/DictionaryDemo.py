# d = {
#     "name":"Mahek",
#     "email":"mahek@gmail.com",
#     "phone":"7485859685",
#     12 : "dfdf",
#     41.56:"ddfff",
#     True : "dfgf",
#     (10,20,30):"dffdf",
#     # [10,20,30]:"fddf"
#     # {10,20,30} : "ffdff"
    
# }


# s = {
#     "name":"Neha",
#     "email":"neha@gmial.com",
#     "lang" : ["Hindi","english"],
# }

# print(s['name1'])
# print(s.get("name1"))
# print(s.values())
# print(s.keys())
# print(s.items())


# s['name'] = "abc"
# s['age'] = 50
# s.update({"age":50,"Gender":"Female"})
# print(s)


# d = {
#     "In":"India",
#     "USA":"USA",
#     "CAN":"Canada",
#     "AUS":"australia"
# }

# d.pop("In")
# d.popitem()
# d.clear()
# del d
# print(d)


# for i,j in d.items():
#     print(i)
#     print(j)

# for i in d.keys():
#     print(i)

# for i in d.values():
#     print(i)

# k = d.copy()
# k = dict(d)
# print(k)


# person = {
#     "name":"Meet",
#     "email":"meet@gmail.com",
#     "age" : 23,
#     "address" : {
#         "country":"India",
#         "state":"Gujarat",
#         "city":"Surat"
#     },
#     "lang":["Gujarati","Hindi","English"]
# }

# print(person['address']['country'])
# print(person['lang'][1])



# x = ("a","b","c")
# y = "abc"

# d = dict.fromkeys(x,y)
# print(d)


# a = ("a","b","c")
# b = (10,20,30)
# d  =zip(a,b)
# print(dict(d))
# print(list(d))



d = {
    "In":"India",
    "USA":"USA",
    "CAN":"Canada",
    "AUS":"australia"
}

# d.setdefault("In","xyz")
# d.update({"In":"xyz"})
# print(d)