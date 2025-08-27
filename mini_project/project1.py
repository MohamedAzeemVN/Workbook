import random
Player=True
Dealer=True
deck=[2,3,4,5,6,7,8,9,10,2,3,4,5,6,7,8,9,10,2,3,4,5,6,7,8,9,10,2,3,4,5,6,7,8,9,10,
      'J','Q','K','A','J','Q','K','A','J','Q','K','A','J','Q','K','A']
player_hand=[]
dealer_hand=[]

def deal_card(turn):
    card=random.choice(deck)
    turn.append(card)
    deck.remove(card)

def total(turn):
    total=0
    face_cards=['K','J','Q']
    for card in turn:
        if card in range(1,11):
            total+=card
        elif card in face_cards:
            total+=10
        else:
            if total>11:
                total+=1
            else:
                total+=11
    return total

def reveal_dealerhand():
    if len(dealer_hand)==2:
        return dealer_hand[0]
    elif len(dealer_hand)>2:
        return dealer_hand[0],dealer_hand[1]

for _ in range(2):
    deal_card(dealer_hand)
    deal_card(p
# print(dealer_hand)
# print(player_hand)

while Player or Dealer:
    print(f"Dealer have {reveal_dealerhand()} and X")
    print(f"You have {player_hand} for a total of {total(player_hand)}")
    if Player:
        stay_or_hit=input("1.Stay\n2.Hit\n")
    if total(dealer_hand)>16:
        Dealer=False
    else:
        deal_card(dealer_hand)
    if stay_or_hit=='1':
        Player=False
    elif stay_or_hit=='2':
        deal_card(player_hand)
    else:
        print("Invalid Output:- Must select 1 or 2")
    if total(player_hand)>=21:
        break
    elif total(dealer_hand)>=21:
        break

if total(player_hand)==21:
    print(f"You have {player_hand} for a total of {total(player_hand)} and the dealer have {dealer_hand} for a total of {total(dealer_hand)}")
    print("Blackjack! YOU WIN !!!!!!!!!!")
elif total(dealer_hand)==21:
    print(f"You have {player_hand} for a total of {total(player_hand)} and the dealer have {dealer_hand} for a total of {total(dealer_hand)}")
    print("Blackjack! DEALER WINS !!!!!!!")
elif total(player_hand)>21:
    print(f"You have {player_hand} for a total of {total(player_hand)} and the dealer have {dealer_hand} for a total of {total(dealer_hand)}")
    print("You Bust! DEALER WINS !!!!!!!!")
elif total(dealer_hand)>21:
    print(f"You have {player_hand} for a total of {total(player_hand)} and the dealer have {dealer_hand} for a total of {total(dealer_hand)}")
    print("Dealer Bust! YOU WIN !!!!!!!!!")
elif total(player_hand) > total(dealer_hand):
    print(f"You have {player_hand} for a total of {total(player_hand)} and the dealer have {dealer_hand} for a total of {total(dealer_hand)}")
    print("YOU WIN !!!!!!!")
elif total(player_hand) < total(dealer_hand):
    print(f"You have {player_hand} for a total of {total(player_hand)} and the dealer have {dealer_hand} for a total of {total(dealer_hand)}")
    print("You Lose! DEALER WINS !!!!!!")
else:
    print(f"You have {player_hand} for a total of {total(player_hand)} and the dealer have {dealer_hand} for a total of {total(dealer_hand)}")
    print("its a Draw!!")