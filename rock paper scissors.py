import random

choices = ('r', 'p', 's')
emojis = {'r': '🪨', 'p': '📄', 's': '✂️'}

while True:
    user_choice = input("rock, paper or scissors? (r/p/s): ").lower()

    if user_choice not in choices:
        print("invalid choice")
        continue

    computer_choice = random.choice(choices)

    print(f"you chose {emojis[user_choice]}")
    print(f"computer chose {emojis[computer_choice]}")

    if user_choice == computer_choice:
        print("tie")
    elif ((user_choice == 'r' and computer_choice == 's') or
          (user_choice == 's' and computer_choice == 'p') or
          (user_choice == 'p' and computer_choice == 'r')):
        print('YOU WIN!')
    else:
        print('you lost TT')

    while True:
        still_continue = input("Still want to continue? (y/n): ").lower()

        if still_continue not in ('y', 'n'):
            print("Invalid choice")
            continue                  # y/n bayek aru type bhaye

        break                         # so it doesnot keep on asking y/n

    if still_continue == 'n':
        print("thanks for playing!")
        break          #yo firstt loop break garna









