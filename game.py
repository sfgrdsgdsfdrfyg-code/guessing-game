#!/usr/bin/env python3
"""Simple Number Guessing Game"""

import random

def main():
    print("=" * 40)
    print("   NUMBER GUESSING GAME   ")
    print("=" * 40)
    
    secret = random.randint(1, 100)
    attempts = 0
    best_score = None
    
    while True:
        try:
            guess = int(input("\nGuess a number (1-100): "))
            attempts += 1
            
            if guess < secret:
                print("Too low! 📈")
            elif guess > secret:
                print("Too high! 📉")
            else:
                print(f"\n🎉 YOU WIN! The number was {secret}")
                print(f"Attempts: {attempts}")
                
                if best_score is None or attempts < best_score:
                    best_score = attempts
                    print(f"🏆 New best score: {best_score}")
                else:
                    print(f"Best score: {best_score}")
                
                break
        except ValueError:
            print("Please enter a valid number!")

if __name__ == "__main__":
    main()
