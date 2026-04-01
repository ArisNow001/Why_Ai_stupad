import random
import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def sigmoid_deriv(x):
    return x * (1 - x)

input_size = 2   # low, high
hidden_size = 4  # скрытый слой
output_size = 1  # guess
lr = 0.1         # спид

W1 = np.random.randn(input_size, hidden_size)
b1 = np.zeros((1, hidden_size))
W2 = np.random.randn(hidden_size, output_size)
b2 = np.zeros((1, output_size))

choice = int(input("Ai(1) или Random(2) или [Вставь названия потом](3): "))
iterations = int(input("Количесво итераций: "))
i2 = 0
Win = 1000
Lose = 0
popitok = []
if choice == 1:
  for _ in range(10000):
    zag = random.randint(1, 1000)
    low = 1
    high = 1000
    i = 0

    while True:
        i += 1

    
        x = np.array([[low, high]]) / 100 
        h = sigmoid(x @ W1 + b1)           
        y = sigmoid(h @ W2 + b2)      
        guess = int(low + y[0][0] * (high - low))  


        print(guess)

        
        if guess == zag:
            print(str(zag) + " УРА, иди нахуй " + str(i) + " попыток")
            reward = 1 / i 
            error = reward - y

            dW2 = h.T @ (error * sigmoid_deriv(y))
            db2 = error * sigmoid_deriv(y)
            dW1 = x.T @ ((error * sigmoid_deriv(y)) @ W2.T * sigmoid_deriv(h))
            db1 = (error * sigmoid_deriv(y)) * W2.T * sigmoid_deriv(h)

            W1 += lr * dW1
            b1 += lr * db1
            W2 += lr * dW2
            b2 += lr * db2

            if i < Win: Win = i
            if i > Lose: Lose = i
            break
        elif guess < zag:
            print("Низко!")
            low = guess + 1
        else:
            print("Много!")
            high = guess - 1
  print("Иди нахуй")
  for _ in range(iterations):
    i2+=1
    zag = random.randint(1, 1000)
    low = 1
    high = 1000
    i = 0
    
    while True:
        i+=1
        x = np.array([[low, high]]) / 100 
        h = sigmoid(x @ W1 + b1)           
        y = sigmoid(h @ W2 + b2)      
        guess = int(low + y[0][0] * (high - low))  
        print(f"{guess}?")
        if guess == zag:
            print(str(zag) + " УРА, иди нахуй " + str(i) + " попыток")
            popitok.append(i)
            if i > Lose:
                Lose = i
            elif i < Win:
                Win = i
            break
        elif guess < zag:
            print("Низко!")
            low = guess + 1
        else:
            print("Много!")
            high = guess - 1

elif choice == 2:
 for _ in range(iterations):
   i2+=1
   zag = random.randint(1, 1000)
   low = 1
   high = 1000
   i = 0
   while True:
    i+=1
    guess = random.randint(low, high)
    print(f"{guess}?")
    if guess == zag:
        print("УРА, иди нахуй " + str(i) + " попыток")
        popitok.append(i)
        if i > Lose:
            Lose = i
        elif i < Win:
            Win = i
        break
    elif guess < zag:
        print("Низко!")
        low = guess + 1
    else:
        print("Много!")
        high = guess - 1

elif choice == 3:
 for _ in range(iterations):
   i2+=1
   zag = random.randint(1, 1000)
   low = 1
   high = 1000
   i = 0
   while True:
    i+=1
    guess = (high + low) // 2
    print(f"{guess}?")
    if guess == zag:
        print("УРА, иди нахуй " + str(i) + " попыток")
        popitok.append(i)
        if i > Lose:
            Lose = i
        elif i < Win:
            Win = i
        break
    elif guess < zag:
        print("Низко!")
        low = guess + 1
    else:
        print("Много!")
        high = guess - 1

print("Самая быстрая победа: " + str(Win))
print("Самая медленная победа: " + str(Lose))
print("Всего попыток: " + str(iterations))
print("Среднее количество попыток: " + str(sum(popitok)/len(popitok)))