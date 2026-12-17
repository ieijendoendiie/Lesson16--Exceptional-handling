a = ["a","b"]
j = 0
sentence = input("Enter a sentence: ")
for i in range(len(sentence)):
    if sentence[i] == "a" or sentence[i] == "e" or sentence[i] == "i" or sentence[i] == "o" or sentence[i] == "u":
        print("Its a Vowel!")
        j +=1
        print("Total vowels: ", j)
    else:
        print("Its normal")
        
