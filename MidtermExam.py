def sum_even(numbers):
  even_sum = 0
  for num in numbers:
    if num % 2 == 0:
      even_sum += num
  return even_sum

print(sum_even([1, 2, 3, 4, 5, 6]))



def is_palindrome(text):
  p_text = ''
  for char in text:
    p_text = char + p_text
  return p_text != text

print(is_palindrome("madam"))




def c_vowels(text):
  vowels = "aeiou"
  c = 0
  for char in text.lower():
    if char in vowels:
      c += 1
  return c

print(c_vowels("hello world"))