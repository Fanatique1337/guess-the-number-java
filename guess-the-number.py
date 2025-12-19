#!/usr/bin/env python3

import json
import random

number_to_guess = random.randint(1, 100)
attempts = 0
print("Welcome to the Number Guessing Game!")
while True:
    guess = input("Enter your guess (1-100) or 'q' to quit: ")
    if guess.lower() == 'q':
        print("Thanks for playing!")
        break
    guess = int(guess)
    attempts += 1
    if guess < number_to_guess:
        print("Too low! Try again.")
    elif guess > number_to_guess:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts.")
        break

with open('leaderboard.json', 'r') as file:
    leaderboard = json.load(file)
leaderboard.append({'attempts': attempts})
leaderboard = sorted(leaderboard, key=lambda x: x['attempts'])[:10]
with open('leaderboard.json', 'w') as file:
    json.dump(leaderboard, file, indent=4)
print("Current Leaderboard:")
for entry in leaderboard:
    print(f"Attempts: {entry['attempts']}") 