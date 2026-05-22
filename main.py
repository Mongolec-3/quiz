question = {
    "2+2*2":"6", "сколько глаз у паука":"8", "весит груша нельзя скушать?":"лампочка"
}
score = 0
for q, a in question.items():
    user_answer = input(q)
    if user_answer.lower() ==a.lower():
        print("правильно")
        score += 1
    else:
        print("неправильно")
print(F"ваш результат {score} bp {len(question)}")