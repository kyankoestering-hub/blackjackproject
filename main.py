import random
import art

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
cards_player = []
cards_dealer = []
want_to_play = "yes"

def dealer_dealer():
    cards_dealer.append(cards[random.randint(0, len(cards)-1)])
    return cards_dealer

def dealer_player():
    cards_player.append(cards[random.randint(0, len(cards) - 1)])
    return cards_player

def game_check():
    global game_over
    global another_card
    global cards_player
    if sum(cards_player) == 21:
        another_card = "no"
        return "blackjack, you win!"
    elif sum(cards_player) > 21:
        if 11 in cards_player:
            cards_player[cards_player.index(11)] = 1
            return ""
        else:
            another_card = "no"
            return "over 21, you lose!"
    else:
        return ""

def game_check_dealer():
    global another_card
    if sum(cards_player) > 21:
        another_card = "no"
        return "The dealer is over 21, you win!"
    else:
        return ""

def Blackjack():
    global cards_player
    global cards_dealer
    global another_card
    global game_over
    global emergency_stop
    global game_check
    global game_check_dealer
    global want_to_play

    emergency_stop = False
    want_to_play = "yes"
    game_over = False

    dealer_dealer()
    dealer_dealer()
    dealer_player()
    dealer_player()

    print(f"{art.logo}\n welcome to blackjack")
    print(f"user: {cards_player} {sum(cards_player)} \ndealer: [{cards_dealer[0]}]")
    if sum(cards_player) > 21 or sum(cards_player) == 21 or sum(cards_dealer) == 21:
        print(game_check())
    else:
        another_card = input("Do you want another card (yes/no): ")

    while  another_card == "yes":
        dealer_player()
        game_check()
        print(f"user: {cards_player} {sum(cards_player)} \ndealer: [{cards_dealer[0]}]")
        if game_check() == "blackjack, you win!" or game_check() == "over 21, you lose!":
            print(game_check())
            another_card = "no"
            emergency_stop = True
        elif game_check() == "":
            another_card = input("Do you want another card (yes/no): ")

    if emergency_stop == False and  another_card == "no":
        if sum(cards_dealer) <= 21 and sum(cards_player) < 21:
            if another_card == "no":
                while sum(cards_dealer) < 17:
                    dealer_dealer()
                if sum(cards_dealer) > sum(cards_player):
                    if game_check_dealer == "The dealer is over 21, you win!":
                        print(game_check_dealer)
                    else:
                        print(f"user: {cards_player} {sum(cards_player)} \ndealer: {cards_dealer} {sum(cards_dealer)}")
                        print("you lose")
                elif sum(cards_dealer) < sum(cards_player):
                    print(f"user: {cards_player} {sum(cards_player)} \ndealer: {cards_dealer} {sum(cards_dealer)}")
                    print("you win")
                elif sum(cards_dealer) == sum(cards_player):
                    print(f"user: {cards_player} {sum(cards_player)} \ndealer: {cards_dealer} {sum(cards_dealer)}")
                    print("Tie")
        else:
            if game_check_dealer == "The dealer is over 21, you lose!":
                print(game_check_dealer)

while want_to_play == "yes":
    Blackjack()
    want_to_play = input("do you want to play again? (yes/no): ")
    cards_player = []
    cards_dealer = []