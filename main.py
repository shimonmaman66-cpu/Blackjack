
import random

def create_deck():
    deck =[]
    special_suits = ["J","Q","K","A"]
    for i in range(1,14):
        for _ in special_suits:
            if i == 11:
                deck.append({special_suits[0]:10})
            elif i == 12:
                deck.append({special_suits[1]:10})

            elif i == 13:
                deck.append({special_suits[2]:10})
            elif i == 1:
                deck.append({special_suits[3]:i})
            else:
                deck.append({i:i})

    return deck
 

def shuffle_deck(deck):
    random.shuffle(deck)



def deal_cards(mixed_deck):
    player_card_1 = mixed_deck.pop()
    player_card_2 = mixed_deck.pop()
    player = [player_card_1, player_card_2]
    computer_card_1 = mixed_deck.pop()
    computer_card_2 = mixed_deck.pop()
    computer = [computer_card_1, computer_card_2]
    return player, computer


def calculate_cards(hand):
    total = 0
    aces = 0
    for card in hand:
        total += sum(card.values())
        if "A" in card:
            aces += 1
    if aces > 0 and total + 10 <=21:
        total += 10

    return total

def stand_or_draw(total,mixed_deck,player):
    print(f"Your hand: {player} | Total: {total}")
    while total < 21:
        bet = input("Draw or stand? [d/s]: ").strip().lower()
        if bet == "d":
            new_card = mixed_deck.pop()
            print(f"You drew: {new_card}")
            player.append(new_card)
            total = calculate_cards(player)
            print(f"Your hand: {player} | Total: {total}")
        if bet == "s":
            break
    return total

def computer_turn(computer, mixed_deck):
    computer_total = calculate_cards(computer)
    print("Computer's turn")
    print(f"Computer's hand: {computer} | Total: {computer_total}")
    while computer_total <= 17:
        new_card = mixed_deck.pop()
        computer.append(new_card)
        computer_total = calculate_cards(computer)
        print(f"Computer draws: {new_card}")
        print(f"Computer's hand: {computer} | Total: {computer_total}")
    return computer_total

def final_calculate(player_total, computer_total):
    if player_total > 21:
        return "Computer won"

    if computer_total > 21:
        return "You win!"

    if player_total > computer_total:
        return "You win!"

    if computer_total > player_total:
        return "Computer won"
    return "Draw"


def display_game():
    print("=== Blackjack ===")
    deck = create_deck()
    shuffle_deck(deck)

    player, computer = deal_cards(deck)
    player_total = calculate_cards(player)
    player_total = stand_or_draw(player_total, deck, player)
    if player_total > 21:
        computer_total = calculate_cards(computer)
    else:
        computer_total = computer_turn(computer, deck)
    print(f"Final score: You {player_total} | Computer {computer_total}")
    print(final_calculate(player_total, computer_total))


display_game()