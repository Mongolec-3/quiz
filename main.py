import time
question = {
    "2+2*2=":"6", "сколько глаз у паука?":"8", "весит груша нельзя скушать?":"лампочка"
}
score = 0
for q, a in question.items():
    start_time = time.time()
    user_answer = input(q + "")
    end_time = time.time()
    if round(end_time - start_time, 1) >10:
        print("вы не уложились во время")
        user_answer = "```"
    print(F"время ответа {round(end_time - start_time,1)} сек")

    if user_answer.lower() ==a.lower():
        print("правильно")
        score += 1
    else:
        print("неправильно")
print(F"ваш результат {score} из {len(question)}")