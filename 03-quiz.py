import json

points = 0

def show_question(question):
    global points

    print("--------")
    print(question["q"])
    print("a: ", question["a"])
    print("b: ", question["b"])
    print("c: ", question["c"])
    print("d: ", question["d"])
    print()
    answer = input("Wskaż odpowiedź: ")

    if answer == question["ca"]:
        points += 1
        print("Prawidłowa odpowiedź")
    else:
        print("Zła odpowiedź. Prawidłowa odpowiedź to: ", question["ca"])


with open("quiz.json", "r", encoding="utf-8") as json_file:
    questions = json.load(json_file)

for i in range(0,len(questions)):
    show_question(questions[i])

print("Zdobyte punkty: " + str(points) + "/" + str(len(questions)))
