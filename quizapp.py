questions = ["What is 2*2? ", "What is 8+7? ", "What is 4/2? "]
answers = [4, 15, 2]
count = 0

print("Welcome to Math Quiz!")

for i in range(len(questions)):
    user_answer = int(input(questions[i]))
    if user_answer == answers[i]:
        count += 1
        print("Correct answer!")
    else:
        print("Wrong! Correct answer is: ", answers[i])

percentage = (count / len(questions)) * 100
print()
match count:
    case 0:
        print(f"Try harder! Your score is: {count}/{len(questions)} and percentage is: {percentage:.2f}%")
    case 1:
        print(f"Good try! Your score is: {count}/{len(questions)} and percentage is: {percentage:.2f}%")
    case 2:
        print(f"So close! Your score is: {count}/{len(questions)} and percentage is: {percentage:.2f}%")
    case 3:
        print(f"Excellent! Your score is: {count}/{len(questions)} and percentage is: {percentage:.2f}%")