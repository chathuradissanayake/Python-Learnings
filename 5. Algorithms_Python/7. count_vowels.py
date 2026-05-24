#Count Vowels

text = "hello world"
vowels = ["a", "e", "i", "o", "u"]
count = 0

for a in text.lower():
    if a in vowels:
        count +=1

print(count)



