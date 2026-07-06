import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
player_cards = []
computer_cards = []

keep_playing = 'n'
start_game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
while start_game == "y":
    player_cards = []
    computer_cards = []
    #generate own and computer's cards
    for i in range(2):
        player_cards.append(random.choice(cards))
        computer_cards.append(random.choice(cards))

    #keep score
    player_score = sum(player_cards)
    computer_score = sum(computer_cards)

    print(f"Your current cards: {player_cards}, current score: {player_score}")
    print(f"Computer's first card: {computer_cards[0]}")

    start_game = 'n'

    keep_playing = input("Type 'y' to get another card, type 'n' to pass: ")
    print("\n" * 3)

    #player's turn
    while keep_playing == 'y':
        player_cards.append(random.choice(cards))

        player_score = sum(player_cards)

        print(f"Your current cards: {player_cards}, current score: {player_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if player_score > 21 and (11 in player_cards):
            player_cards[player_cards.index(11)] = 1
            player_score = sum(player_cards)

        if player_score > 21:
            keep_playing = 'n'
        else:
            keep_playing = input("Type 'y' to get another card, type 'n' to pass: ")

    #computer's turn
    computer_score = sum(computer_cards)
    player_score = sum(player_cards)

    while computer_score < 17:
        computer_cards.append(random.choice(cards))
        computer_score = sum(computer_cards)

    print(f"Your final hand: {player_cards}, final score: {player_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")

    if player_score > 21:
        print("You lose")
    elif computer_score > 21:
        print("Opponent went over. You win :D")
    elif computer_score > player_score:
        print("You lose")
    elif player_score > computer_score:
        print("You win :D")
    else:
        print("It's a draw!")

    start_game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
    print("\n"*10)
