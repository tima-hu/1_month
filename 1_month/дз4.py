club_a = ["Айбек", "Саша", "Динара", "Мария", "Илья", "Камилла"]

club_b = ["Динара", "Сергей", "Айбек", "Арслан", "Мария", "Нурия"]
for i in club_a:
    # print(i)
    for b in club_b:
    # print(b)
        if i in b:
            print("ученик посещяющий оба клуба",i)

for i in club_a:
    # print(i)
    for b in club_b:
    # print(b)
        if i in b:
            x=club_b.index(b)
            club_b.pop(x)
            print(club_a + club_b)



all_students = set(club_a) - set(club_b)
print(all_students)
all_students_frozen = frozenset(all_students)
print("Frozenset всех учеников:", all_students_frozen)


all_students_frozen.add("иван") # сдесь ошибка из-за того что fronzenset не изменяемый тип данных
print(all_students_frozen)
