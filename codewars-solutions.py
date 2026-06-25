# === Even or Odd === 
def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else: 
        return "Odd"
    
print(even_or_odd(44))


# === Convert a Number to a String === 
def number_to_string(num):
    text = str(num)
    return text

print(number_to_string(43))


# === Remove String Spaces === 
def no_space(x):
   return x.replace(" ", "") 


# === Vowel Count === 
def get_count(sentence):
    return sum(1 for char in sentence if char in 'aeiouAEIOU')