print("Welcome to the Quiz Game")

player = input("Do you want to play this game? ")

if player.lower() != 'yes':
    quit()

print("Ok, start this game\n")

score = 0

# Question 1
q1 = input("1. How many days are there in a week? ")
if q1.lower() == 'seven' or q1 == '7':
    print("Correct answer\n")
    score += 1
else:
    print("Wrong answer\n")

# Question 2
q2 = input("2. What is the capital of Tamil Nadu? ")
if q2.lower() == 'chennai':
    print("Correct answer\n")
    score += 1
else:
    print("Wrong answer\n")

# Question 3
q3 = input("3. Which is the largest planet in our solar system? ")
if q3.lower() == 'jupiter':
    print("Correct answer\n")
    score += 1
else:
    print("Wrong answer\n")

# Question 4
q4 = input("4. What is 5 + 3? ")
if q4 == '8':
    print("Correct answer\n")
    score += 1
else:
    print("Wrong answer\n")

# Question 5
q5 = input("5. Which language are we using for this quiz? ")
if q5.lower() == 'python':
    print("Correct answer\n")
    score += 1
else:
    print("Wrong answer\n")

# Question 6
q6 = input("6. How many colors are there in a rainbow? ")
if q6.lower() == 'seven' or q6 == '7':
    print("Correct answer\n")
    score += 1
else:
    print("Wrong answer\n")

# Final score
print("Quiz over!")
print("Your score is:", str(score), "/ 6")

if score == 6:
    print("Excellent! Full marks!")
elif score >= 4:
    print("Good job!")
else:
    print("Keep practicing!")