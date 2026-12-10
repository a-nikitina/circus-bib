file = open("books.txt", "a")
file.close()
file = open("readers.txt", "a")
file.close()
file = open("history.txt", "a")
file.close()

def addHistory(action):
    file = open("history.txt", "a", encoding="utf-8")
    file.write(action + "\n")
    file.close()

def readBookUsageHistory():
    file = open("history.txt", "r", encoding="utf-8")
    s = file.readlines()
    file.close()

    history = []
    for line in s:
        line = line.strip()
        if not line.startswith("bookTaken:"):
            continue
        action, book, person = line.split(":", 2)
        history.append({"book": book, "person": person})
    return history

def statistics():
    print("\n1 - Самая популярная книга")
    print("2 - Самый активный читатель")
    d = input("Выбери: ")
    if d == "1":
        history = readBookUsageHistory()
        counts = {}
        best = None
        best_count = 0

        for h in history:
            book = h["book"]
            c = counts.get(book, 0)
            c += 1
            counts[book] = c
            if c > best_count:
                best_count = c
                best = book

        print("Самая популярная книга: " + best)

    elif d == "2":
        history = readBookUsageHistory()
        counts = {}
        best = None
        best_count = 0

        for h in history:
            person = h["person"]
            c = counts.get(person, 0)
            c += 1
            counts[person] = c
            if c > best_count:
                best_count = c
                best = person

        print("Самый активный читатель: " + best)

while True:
    print("\n1 - Книги")
    print("2 - Читатели")
    print("3 - Статистика")
    print("4 - Выход")
    vibor = input("Выбери: ")

    if vibor == "1":
        print("\n1 - Добавить")
        print("2 - Удалить")
        print("3 - Поиск и сортировка")
        d = input("Выбери: ")

        if d == "1":
            a = input("Название: ")
            b = input("Автор: ")
            c = input("Год: ")
            file = open("books.txt", "a", encoding="utf-8")
            n = a + ";" + b + ";" + c
            file.write(n + "\n")
            file.close()
            addHistory("bookAdded:" + n)
            print("Фунтик: Ура! Новая книга появилась!")

        elif d == "2":
            a = input("Какую книгу удалить: ")
            file = open("books.txt", "r", encoding="utf-8")
            s = file.readlines()
            file.close()

            file = open("books.txt", "w", encoding="utf-8")
            nashel = False
            for i in s:
                if a in i:
                    addHistory("bookDeleted:" + i.strip())
                    nashel = True
                else:
                    file.write(i)
            file.close()

            if nashel == True:
                print("Удалено")
            else:
                print("Белладонна: Нарушение! Нет такой книги!")

        elif d == "3":
            a = input("Что искать: ")
            file = open("books.txt", "r", encoding="utf-8")
            s = file.readlines()
            file.close()

            s.sort()
            nashel = False
            for i in s:
                if a in i:
                    print(i)
                    nashel = True
            if nashel == False:
                print("Фокус Мокус: Ничего не найдено.")

    elif vibor == "2":
        print("\n1 - Добавить")
        print("2 - Удалить")
        print("3 - Поиск")
        d = input("Выбери: ")

        if d == "1":
            a = input("Имя: ")
            file = open("readers.txt", "a", encoding="utf-8")
            file.write(a + "\n")
            file.close()
            print("Добавили!")

        elif d == "2":
            a = input("Кого удалить: ")
            file = open("readers.txt", "r", encoding="utf-8")
            s = file.readlines()
            file.close()

            file = open("readers.txt", "w", encoding="utf-8")
            nashel = False
            for i in s:
                if a in i:
                    nashel = True
                else:
                    file.write(i)
            file.close()

            if nashel == True:
                print("Удалено")
            else:
                print("Нет такого")

        elif d == "3":
            a = input("Кого искать: ")
            file = open("readers.txt", "r", encoding="utf-8")
            s = file.readlines()
            file.close()

            for i in s:
                if a in i:
                    print("Найден: " + i)

    elif vibor == "3":
        statistics()

    elif vibor == "4":
        break
