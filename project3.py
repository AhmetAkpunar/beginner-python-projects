
# ✅ Project 3: Word Analysis Tool
# Practice string methods, loops, conditions, lists, and sets.

# Ask the user for a sentence.

# Analyze:

# Character count (excluding spaces)
# Word count
# Unique words (set)
# Longest word
# 👉 Hint: Use split(), len(), set().

sentence = input("Please write a sentence: ")

character_count = sentence.replace(" ","")
#print("Character count (excluding spaces): ", len(character_count))

total_words = sentence.split()
#print("Total Words in the sentence", len(total_words))

#unique_words = set(total_words)
#print("Unique words in the sentence: ", len(unique_words))

#for words in unique_words:print(words)

longest_word =""

for word in total_words:
    if len(word) > len(longest_word):
        longest_word = word
        
print( "Longest word:", longest_word)
print("length:", len(longest_word))