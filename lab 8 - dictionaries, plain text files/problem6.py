# problem 6

word_lst = open("text.txt", encoding="latin-1").read().split()

# part a)
def word_count_store(lst_words):
    word_count = {}
    for word in lst_words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count.update({word : 1})
    return word_count

# print(word_count_store(word_lst)) 

# part b)
def top10(L):
    L = sorted(L, reverse=True)
    return L[:10]

# part c)
def top10words(freq_dict):
    inv_freq = sorted(freq_dict.items(), key = lambda items:items[1], reverse = True)
    top10 = list(inv_freq)[:10]
    return [top10[i][0] for i in range(10)]

freq_dict = word_count_store(word_lst)
print(top10words(freq_dict))