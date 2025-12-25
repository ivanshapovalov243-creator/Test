questions = {
    "Как звали сына Декстера?": "Харрисон",
    "Сколько комаров убил Декстер в начале каждого эпизода, если сезонов 8, а в каждом сезоне по 12 серий?":"95"

}

score = 0
for q, a in questions.items():
    user_answer = input(q + ": ")
    if user_answer.lower() == a.lower():
        print("Правильно")
        score += 1
    else:
        print("Неверно")
print(f"Молодец, ты набрал {score} очка из {len(questions)}")
