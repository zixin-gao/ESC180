import re

def school_list(filename):
    school_lst = []
    with open(filename, 'r') as file:
        for line in file:
            match = re.search(r'[A-Z\s]+([A-Z][a-zA-Z]*)', line)
            if match:
                school_lst.append(match.group(1))
    return school_lst

def school_count(school_lst):
    school_count = {}
    for school in school_lst:
        if school in school_count:
            school_count[school] += 1
        else:
            school_count.update({school : 1})
    return school_count

filename = 'ccc.txt'
school_lst = school_list(filename)
print(school_lst)
# print(school_count(school_lst))
