# def list_to_dict(l1, l2):
#     diction = {}
#     if len(l2) != len(l1):
#         return "Error"
#     for i in range(len(l1)):
#         diction.update({l1[i] : l2[i]})
    
#     return diction

# print(list_to_dict(keys, values))
# keys = ['Ten', 'Twenty', 'Thirty']
# values = [10, 20, 30]


# dict1 = {'Ten': 10, 'Twenty': 20, 'Thirty': 30}
# dict2 = {'Thirty': 30, 'Fourty': 40, 'Fifty': 50}
# dict3 = dict1.copy()
# dict3.update(dict2)
# print(dict3)

# sampleDict = {
#     "class": {
#         "student": {
#             "name": "Mike",
#             "marks": {
#                 "physics": 70,
#                 "history": 80
#             }
#         }
#     }
# }

# print(sampleDict.get("class").get('student').get('marks').get("history"))

# employees = ['Kelly', 'Emma']
# defaults = {"designation": 'Developer', "salary": 8000}

# default = dict()
# for employee in employees:
#     default[employee] = defaults

# print(default)

# sample_dict = {
#     "name": "Kelly",
#     "age": 25,
#     "salary": 8000,
#     "city": "New york"}

# # Keys to extract
# keys = ["name", "salary"]

# for k in keys:
#     sample_dict.pop(k)

# print(sample_dict)
# newDict = {k : sample_dict[k] for k in keys}
# print(newDict)

# sample_dict = {'a': 100, 'b': 200, 'c': 300}

# if 200 in sample_dict.values():
#     print('200 in value')

sample_dict = {
  'Physics': 82,
  'Math': 65,
  'history': 75
}

def get_min_key(dict0):
    min = 100000
    min_key = ''

    for key in dict0:
        if dict0[key] < min:
            min = dict0[key]
            min_key = key
    
    return min_key

print(get_min_key(sample_dict))