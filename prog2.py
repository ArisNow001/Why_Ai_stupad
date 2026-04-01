import random
import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def sigmoid_deriv(x):
    return x * (1 - x)

input_size = 4   # low, high
hidden_size = 4  # скрытый слой
output_size = 1  # guess
lr = 0.1         # спид

W1 = np.random.randn(input_size, hidden_size)
b1 = np.zeros((1, hidden_size))
W2 = np.random.randn(hidden_size, output_size)
b2 = np.zeros((1, output_size))

choice = int(input("Ai(1) или Random(2):"))
iterations = int(input("Количесво итераций: "))
Win = 0
Lose = 0
popitok = 0
g1, r1 = 0, 0
g2, r2 = 0, 0
if choice == 1:
    Win = 0
    Lose = 0

    for _ in range(iterations):

     x = np.array([[g1, r1, g2, r2]])

     # нейросеть
     h = sigmoid(x @ W1 + b1)
     y = sigmoid(h @ W2 + b2)

     guess = round(y[0][0])

    # реальный ответ
     zag = round(random.random())

     print(f"AI: {guess} | True: {zag}")

    # результат
     if guess == zag:
        Win += 1
        reward = 1
        result = 1
        error = reward - y
     else:
        Lose += 1
        result = 0
        error = -y

    # обучение
     dW2 = h.T @ (error * sigmoid_deriv(y))
     db2 = error * sigmoid_deriv(y)

     dW1 = x.T @ ((error * sigmoid_deriv(y)) @ W2.T * sigmoid_deriv(h))
     db1 = (error * sigmoid_deriv(y)) @ W2.T * sigmoid_deriv(h)

     W1 += lr * dW1
     b1 += lr * db1
     W2 += lr * dW2
     b2 += lr * db2
 
    # 🔥 обновляем историю (сдвиг)
     g1, r1 = g2, r2
     g2, r2 = guess, result

elif choice == 2:
 for _ in range(iterations):
    zag = round(random.random())
    guess = round(random.random())
    if guess == zag:
        print(str(guess) + " УРА")
        Win+=1
    else:
        print(str(guess) + " иди нахуй")
        Lose+=1
        high = guess - 1

print("Всего попыток: " + str(iterations))
print("Количества побед: " + str(Win))
print("Количества поражений: " + str(Lose))
print("Шанс победы: " + str(Win/iterations * 100) + "%")
print("Шанс поражения: " + str(Lose/iterations * 100) + "%")