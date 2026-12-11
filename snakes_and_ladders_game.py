#!/usr/bin/env python3
"""Snakes and Ladders — race from square 1 to square 100.

Rules: roll the die and move forward. Land on the foot of a ladder
to climb up; land on a snake's head to slide down. Rolling a 6
grants another roll. An exact roll is needed to land on 100.
First to square 100 wins. Press Enter to roll, 'q' to quit.
"""
import random

SNAKES = {99: 41, 89: 53, 76: 58, 66: 45, 55: 25, 43: 18, 27: 5}
LADDERS = {4: 25, 13: 46, 33: 49, 42: 63, 50: 69, 62: 81, 74: 92}


def roll():
    return random.randint(1, 6)


def show_board(you, cpu):
    print("\nBoard (100 at top-left, 1 at bottom-left):")
    for row in range(9, -1, -1):
        cells = []
        for col in range(10):
            n = row * 10 + (col + 1 if row % 2 == 0 else 10 - col)
            mark = ""
            if n == you and n == cpu:
                mark = "👥"
            elif n == you:
                mark = "😀"
            elif n == cpu:
                mark = "🤖"
            elif n in SNAKES:
                mark = "🐍"
            elif n in LADDERS:
                mark = "🪜"
            cells.append(f"{n:>3}{mark}")
        print(" ".join(cells))
    print(f"You: {you}   Computer: {cpu}")


def move(pos, die):
    new = pos + die
    if new > 100:
        print(f"  Need an exact roll — you stay on {pos}.")
        return pos
    print(f"  Moved to {new}.")
    if new in LADDERS:
        print(f"  🪜 Ladder! Climb up to {LADDERS[new]}!")
        new = LADDERS[new]
    elif new in SNAKES:
        print(f"  🐍 Snake! Slide down to {SNAKES[new]}!")
        new = SNAKES[new]
    return new


def main():
    print("=== Snakes and Ladders ===")
    print("First to square 100 wins. Ladders climb, snakes slide.")
    print("Snakes:", SNAKES)
    print("Ladders:", LADDERS)
    print("Press Enter to roll, 'q' to quit.\n")
    you, cpu = 0, 0
    turn = "you"
    while True:
        show_board(you, cpu)
        if you == 100:
            print("\n🎉 YOU WIN — you reached square 100!")
            break
        if cpu == 100:
            print("\nComputer wins — it reached square 100.")
            break
        if turn == "you":
            try:
                cmd = input("Your turn — press Enter to roll (q to quit): ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print("\nThanks for playing!")
                break
            if cmd == "q":
                print("Thanks for playing!")
                break
            die = roll()
            print(f"You rolled a {die}.")
            you = move(you, die)
            turn = "you" if die == 6 else "cpu"
            if die == 6:
                print("Rolled a 6 — roll again!")
        else:
            die = roll()
            print(f"Computer rolled a {die}.")
            cpu = move(cpu, die)
            turn = "cpu" if die == 6 else "you"
            if die == 6:
                print("Computer rolled a 6 — it rolls again.")


if __name__ == "__main__":
    main()
