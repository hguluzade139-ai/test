import random
deck = []

ranks = ["2", "3", "4", "5", "6", "7", "8",
         "9", "10", "Jack", "Queen", "King", "Ace"]
suits = ["Hearts", "spades", "Clubs", "Diamonds"]
for rank in ranks:
    for suit in suits:
        deck.append(rank + " of " + suit)
random.shuffle(deck)
player_card = [deck.pop(), deck.pop()]
system_card = [deck.pop(), deck.pop()]
table = []
# (heç yerdə istifadə etməyəcəyimiz sayaçlar üçün _ yazmaq adətdir).
for _ in range(5):
    table.append(deck.pop())  # bu dongu 5 defe desteden kart secmek ucundu

print(len(deck))
player_chip = 100
system_chip = 100
pot = 0
print(player_card)
print(table[:3])
decision = input("Your decision:, (1) continue, (2)  10 pot, (3) Pass(Fold): ")
if decision == "3":
    print("You left the game System won ")
else:
    print(table[:4])
    if decision == "1":
        print("You are continueing ")
    elif decision == "2":
        player_chip -= 10
        system_chip -= 10
        pot += 20

rank_values = {"2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8,
               "9": 9, "10": 10, "Jack": 11, "Queen": 12, "King": 13, "Ace": 14}
card = "King of Hearts"
player_score = 0
system_score = 0
all_cards = player_card + table


my_ranks = []
for card in all_cards:
    my_ranks.append(card.split()[0])


bot_cards = system_card + table
bot_ranks = []
for card in bot_cards:
    bot_ranks.append(card.split()[0])

for rank in bot_ranks:
    if bot_ranks.count(rank) == 2:
        system_score = max(system_score, 1)
    elif bot_ranks.count(rank) == 3:
        system_score = max(system_score, 2)

print(table)

for rank in my_ranks:
    if my_ranks.count(rank) == 2:
        player_score = max(player_score, 1)

        print("There are two pair: ", rank)
    elif my_ranks.count(rank) == 3:
        player_score = max(player_score, 2)

        print("There are three set: ", rank)

bot_cards = system_card + table
if player_score > system_score:
    print("You are win ")
    player_chip += pot
elif system_score > player_score:
    print("System won! ")
    system_chip += pot
else:
    print("You are equals ")
    system_chip += pot / 2
    player_chip += pot / 2


print("Your score:", player_score)
print("System score:", system_score)
print("Botun kartları:", system_card + table)
print("My cards:", player_card + table)
