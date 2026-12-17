import random

def deal_cards(deck, count):
    hand = []
    for i in range(count):
        card = deck.pop()
        hand.append(card)
    return hand

suits = ["s", "h", "d", "c"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "T", "J", "Q", "K", "A"]
deck = []

for rank in ranks:
    for suit in suits:
        deck.append(rank+suit)

random.shuffle(deck)



player1 = deal_cards(deck, 2)
player2 = deal_cards(deck, 2)
board = deal_cards(deck, 5)

print(player1)
print(player2)
print(board)
print(len(deck))

for card in board:
    print(f"rank {card[0]} suit {card[1]} strength {ranks.index(card[0])}")