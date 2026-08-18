# question 1
# a
def is_sorted(L):
    if not L or len(L) == 1:
        return True
    
    non_decreasing = all(L[i] <= L[i+1] for i in range(len(L) - 1))
    non_increasing = all(L[i] >= L[i+1] for i in range(len(L) - 1))

    return non_decreasing or non_increasing

def euc_distance(u, v):
    search = u.keys() | v.keys()

    sum = 0
    for idx in search:
        sum += (u.get(idx, 0) - v.get(idx, 0)) ** 2
    
    return (sum) ** 0.5

# def my_movie(movies):
#     for movie, year in movies.items():
#         context = year[:4]
#         if context.isdigit():
#             movies[movie] = int(context)
#         else:
#             movies[movie] = 0
    
#     sorted_movies = dict(sorted(movies.items(), reverse=True, key=lambda item : item[1]))
    
#     return list(sorted_movies.keys())

def my_movie(movies):

    def extract_year(release_date):
        if release_date.startswith("a long time ago"):
            return 0
        else:
            year = release_date[:4]
            return int(year) if year.isdigit() else 0
    
    tuple_movies = [(movie, extract_year(date)) for movie, date in movies.items()]
    sorted_tuple = sorted(tuple_movies, reverse=True, key = lambda item : item[1])

    return [movies for movies, _ in sorted_tuple]

movies = {"Dude, Wheres My Death Star": "a long time ago, in a galaxy far far away",
 "Star Wars: The Force Awakens": "2015, in Los Angeles",
 "Star Wars": "1977, in Los Angeles",
 "Sleepless in Aldera": "a long time ago, in Alderaan City",
 "Jurassic World": "2015, in New York"}

# print(my_movie(movies))

# Question 4
def merge(L1, L2):
    if not L1:
        return L2
    if not L2:
        return L1
    if not L2 and not L2:
        return []
    
    if L1[0] <= L2[0]:
        return [L1[0]] + merge(L1[1:], L2)
    else:
        return [L2[0]] + merge(L1, L2[1:])

   