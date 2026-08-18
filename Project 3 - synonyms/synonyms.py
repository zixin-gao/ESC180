'''Semantic Similarity: starter code

Author: Michael Guerzhoy. Last modified: Nov. 20, 2023.
'''

import math


def norm(vec):
    '''Return the norm of a vector stored as a dictionary, as 
    described in the handout for Project 3.
    '''
    
    sum_of_squares = 0.0  
    for x in vec:
        sum_of_squares += vec[x] * vec[x]
    
    return math.sqrt(sum_of_squares)

def cosine_similarity(vec1, vec2):
    """
    returns the consine similarity between vectors as a float
    """
    prod = 0
    for key in vec1:
        if key in vec2:
            prod += vec1[key] * vec2[key]

    return prod / (norm(vec1) * norm(vec2))

def build_semantic_descriptors(sentences):
    """
    input: list of lists, each list is a sentence, each element in the list is a word
    output: linked dictionary 
    """
    semantic_descriptor = {}

    for sentence in sentences:
        unique_words = set(sentence)

        for word in unique_words:
            if word not in semantic_descriptor:
                semantic_descriptor[word] = {}

            for comparing_words in unique_words:
                if comparing_words != word:
                    if comparing_words not in semantic_descriptor[word]:
                        semantic_descriptor[word][comparing_words] = 0
                    semantic_descriptor[word][comparing_words] += 1

    return semantic_descriptor

def build_semantic_descriptors_from_files(filenames):
    """
    input: list of filenames
    output: semantic descriptors of all words in the files
    """
    sentences = []

    for filename in filenames:
        text = open(filename, 'r', encoding='latin1').read().lower().replace('\n', ' ').replace(',', ' ').replace('-', ' ').replace('--', ' ').replace(':', ' ').replace(';', ' ').replace('!', '.').replace('?', '.')
        text = ' '.join(text.split())
        text_sentences = text.split('.')        # now have a list of sentences
        for sentence in text_sentences:
            words = sentence.strip().split()
            if words:   # ensures not appending empty list
                sentences.append(words)
    
    return build_semantic_descriptors(sentences)

def most_similar_word(word, choices, semantic_descriptors, similarity_fn):
    """
    Find the most semantically similar word from a list of choices
    Returns: str: The most similar word from the choices.
    """
    max_score = -2  
    most_similar = None

    word_descriptor = semantic_descriptors.get(word, None)

    for choice in choices:
        choice_descriptor = semantic_descriptors.get(choice, None)

        # If either descriptor is missing, similarity is -1
        if word_descriptor is None or choice_descriptor is None:
            similarity = -1
        else:
            try:
                similarity = similarity_fn(word_descriptor, choice_descriptor)
            except (TypeError, ValueError):
                similarity = -1

        # Update the most similar word if this similarity is the highest so far
        if similarity > max_score:
            max_score = similarity
            most_similar = choice

    return most_similar

    
def run_similarity_test(filename, semantic_descriptors, similarity_fn):
    correct = 0
    text = open(filename, encoding='latin1').read().split("\n")

    for i in range(len(text)):
        line = text[i].split()
        word = line[0]
        answer = line[1]
        choices = []
        choices.extend(line[2:])
        
        if most_similar_word(word, choices, semantic_descriptors, similarity_fn) == answer:
            correct += 1
    
    return float(correct) / float(len(text)) * 100.0

# sem_descriptors = build_semantic_descriptors_from_files(["wp.txt", "sw.txt"])
# res = run_similarity_test("test.txt", sem_descriptors, cosine_similarity)
# print(res, "of the guesses were correct")
# print(cosine_similarity({"a": 1, "b": 2, "c": 3}, {"b": 4, "c": 5, "d": 6}))

# sentences = [["i", "am", "a", "sick", "man"],
#  ["i", "am", "a", "spiteful", "man"],
#  ["i", "am", "an", "unattractive", "man"],
#  ["i", "believe", "my", "liver", "is", "diseased"],
#  ["however", "i", "know", "nothing", "at", "all", "about", "my",
#  "disease", "and", "do", "not", "know", "for", "certain", "what", "ails", "me"]]

# # print(build_semantic_descriptors(sentences))
# print(build_semantic_descriptors_from_files(['test1.txt', 'test2.txt']))
