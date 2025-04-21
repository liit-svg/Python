# Problem 1 - Odd Numbers

def sum_odd(numbers):
    s = 0
    for n in numbers:
        if n % 2 != 0:
            s += n
    return s
print(sum_odd([1,2,3,4,5,6]))






# Problem 2 - Not_Palidrome

def is_not_palindrome(text):
    p_text = ''
    for char in text:
     p_text = char + p_text
    return p_text != text

print(is_not_palindrome("rotator"))




# Problem 3 - Consonant

def c_consonant(text):
    consonants = "bcdfghjklmnpqrstvwxyz"
    c = 0
    for char in text:
        if char in consonants:
            c += 1
    return c

print(c_consonant("hello world"))

def c_consonant(text):
    c = 0
    for x in text:
        if x == 'B' or x == 'b' or x == 'C' or x == 'c' or x == 'D' or x == 'd' or x == 'F' or x == 'f' or x == 'G' or x == 'g' or x == 'H' or x == 'h' or x == 'J' or x == 'j' or x == 'K' or x == 'k' or x == 'L' or x == 'l' or x == 'M' or x == 'm' or x == 'N' or x == 'n' or x == 'P' or x == 'p' or x == 'Q' or x == 'q' or x == 'R' or x == 'r' or x == 'S' or x == 's' or x == 'T' or x == 't' or x == 'V' or x == 'v' or x == 'W' or x == 'w' or x == 'X' or x == 'x' or x == 'Y' or x == 'y' or x == 'Z' or x == 'z':
            c += 1
    return c  
    
    text = "Hello, World!"
print(c_consonant("Hello world"))