numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print("Квадраты:", squared)


even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Чётные числа:", even_numbers)



words = ["кот", "слон", "я", "питон", "дом"]
sorted_words = sorted(words, key=lambda word: len(word))
print("Сортировка по длине:", sorted_words)




