# Typing Speed Game
# Objective: Test and improve your typing speed and accuracy by typing the displayed sentence as fast as possible.

import time
import random

sentences = [
    "The sun sets in the west",
    "They ate dinner at six",
    "I am walking in the park",
    "The computer is broken",
    "The dog barked loudly",
]

sentences = random.choice(sentences)
print("Type Sentences As Fast As You Can\n:")
print(f'{sentences}\n')

print("Welcome To Typing Speed Game")

start_timer = time.time()

user = input("Type:")

end_timer = time.time()

time_taken = end_timer - start_timer

words = len(sentences.split())
wpm = (words / time_taken) * 60

print("\nTime Taken: {:.2f} seconds".format(time_taken))
print("Words Per Minute (WPM): {:.2f}".format(wpm))

print("Thanks For Playing")
