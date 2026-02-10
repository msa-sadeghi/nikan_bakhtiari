# counter = 1
# while counter <= 5:
#     print("counter is:", counter)
#     counter += 1
# print("finished")

# time = 5
# while time > 0:
#     print(time)
#     time -= 1
# print("finished")

# while True:
#     user_input = input("do you want to quit? y or n ? : ")
#     if user_input == "y":
#         break
#     print("ok")

# for i in range(1,7):
#     print(i)

# for i in range(0, 10, 2):
#     print(i)

# for i in range(1, 11):
#     if i == 5:
#         break
#     print(i)

# for i in range(1, 11):
#     if i == 5:
#         continue
#     print(i)


# n = int(input("enter a number: "))
# for i in range(1, 11):
#     result = n * i
#     print(f"{n} * {i} = {result}")

import time

countdown = 10
while countdown > 0:
    print(countdown)
    time.sleep(1)
    countdown -= 1

print("Booommm")