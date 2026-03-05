import random

print("ЧЕГО СКАЗАТЬ-ТО ХОТЕЛ, МИЛОК?!")

bye_count = 0

while True:
    phrase = input("> ")

    # Проверяем: кричим ли мы (все буквы заглавные)
    if phrase == phrase.upper():
        
        if phrase == "ПОКА!":
            bye_count += 1

            if bye_count == 3:
                print("ДО СВИДАНИЯ, МИЛЫЙ!")
                break
            else:
                year = random.randint(1930, 1950)
                print("НЕТ, НИ РАЗУ С", year, "ГОДА!")
        else:
            bye_count = 0
            year = random.randint(1930, 1950)
            print("НЕТ, НИ РАЗУ С", year, "ГОДА!")
    
    else:
        bye_count = 0
        print("АСЬ?! ГОВОРИ ГРОМЧЕ, ВНУЧЕК!")