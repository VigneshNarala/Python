strs = input("Enter a string: ") 
vowels = "aeiouAEIOU" 
def vowel(char): 
    return char in vowels 
 
vowel_count = len(list(filter(vowel, strs))) 
print("Number of vowels:", vowel_count)