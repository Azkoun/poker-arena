import random

def deal_hand(deck):
    hand = []
    card1 = deck.pop()
    card2 = deck.pop()
    hand.append(card1)
    hand.append(card2)
    return hand

suits = ["s", "h", "d", "c"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "T", "J", "Q", "K", "A"]
deck = []

for rank in ranks:
    for suit in suits:
        deck.append(rank+suit)

random.shuffle(deck)



player1 = deal_hand(deck)
player2 = deal_hand(deck)

print(player1)
print(player2)
print(len(deck))