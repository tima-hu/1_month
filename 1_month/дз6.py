def max_of_three(a,b,c):
    return max(a,b,c)


print(max_of_three(5,12,9))


def count_vowels(s):
    vowels = 'аеёиоуыэюя'
    count = 0
    for char in s.lower():
        if char in vowels:
            count += 1
    return count

print(count_vowels("Привет мир"))




def is_palindrome(word):
    if word == word[::-1]:
        print(word,"это плиндром")
    else:
        print("это не палиндром")

print(is_palindrome("шалаш"))