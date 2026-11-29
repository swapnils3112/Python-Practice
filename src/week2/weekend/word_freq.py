#  Saturday: download a public-domain text from Project Gutenberg (https://www.gutenberg.org),
# for example a technical or engineering book. Write wordfreq.py , which:
# reads the file with open(...) (you'll learn the details next week, so a basic read() is enough)

# converts the text to lowercase, removes punctuation (hint: str.translate or re) and splits into words
# prints the 20 most common words and their counts


# read the file

import os

print(os.getcwd())

from collections import Counter

table={
            ord("?") : None,
            ord(",") : None,
            ord(".") : None,
            ord("!") : None,
            ord("'") : None

        }   

# with open("sample_text.txt", "r",encoding="utf-8") as my_file:  
#     text = my_file.read() # converting whole file into the list
#     text = text.translate(table) # here adding the removeal of punctuation
#     text = text.lower() #
#     words = text.split() # getting each word here split the whole string into separe words
#     counts = Counter(words)
#     print(counts.most_common(20))

        

# here "with" will responsible to automatically close the file
#  my_file = open("sample_text.txt", "r",encoding="utf-8") # here we open but at end we need to close the file explicitly
#my_file.close() # this we need to do manually but when you opend the file "with" then this will not required


my_dict = dict()

with open("sample_text.txt", "r",encoding="utf-8") as my_file:  
    text = my_file.read()
    text = text.translate(table)
    text = text.lower()
    words = text.split()
    for word in words:
        if word in my_dict: # checking the word already exists in the list
            my_dict[word] = my_dict[word] + 1   # adding the counter     
        else:
            my_dict[word]  = 1

    sorted_words = sorted(my_dict.items(),key = lambda item : item[1],reverse=True)
    #print(type(sorted_words))
    top_20 = sorted_words[:20]
    #print(type(top_20))
    #print(top_20)
    # for word,count in top_20:
    #     print(word,count)

########### SUNDAY *******************

# add a stop-word set (the, and, of, ...) and exclude those words from the counts

# print the number of unique words and the average word length

# redo your counting code with Counter.most_common() and compare its length with your hand-written version

# push the project to GitHub and add 5 lines to LEARNING_LOG.md


stop_word = ("the","and","of", "i", "to", "it", "in", "that", "not", "a", "from", "but","are", "all", "on", "as", "at","me", "is", "you", "so")
unique_words = []
avg_len_list = []

for common in sorted_words.copy(): # here iterating over the the copy of the list not original list because we are changing/remvoing the item from tht list
    if common[0] in stop_word:
        sorted_words.remove(common)
        #print(common[1])
    if common[1] == 1:  # here we are checking the uniqueness if tuple's second item which is count  
       unique_words.append(common[0])  
    avg_len_list.append(len(common[0])) # adding the length in to the list
    

print(sorted_words)
print(unique_words)

avg_len_int = sum(avg_len_list) / len(avg_len_list) # calculating the average

print(f"Average word length {avg_len_int}")

