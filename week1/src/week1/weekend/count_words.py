#  count_words(text), which returns a dict of word → count "a b a" → {'a': 2, 'b':1}


def count_words(word:str):
    my_dict = {}
    lst =[]
    for c in word:
        if ( c not in lst):
            lst.append(c)            
            my_dict[c] = word.count(c)
    return my_dict   


str = input("Enter the string")

dict_count = count_words(str)

print(dict_count)
