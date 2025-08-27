import streamlit as st
import random

# Initialize session state to preserve game state between runs
if "deck" not in st.session_state:
    st.session_state.deck = [2, 3, 4, 5, 6, 7, 8, 9, 10] * 4 + ['J', 'Q', 'K', 'A'] * 4
    st.session_state.player_hand = []
    st.session_state.dealer_hand = []
    st.session_state.player_active = True
    st.session_state.dealer_active = True
    st.session_state.game_over = False


# Functions
def deal_card(turn):
    card = random.choice(st.session_state.deck)
    turn.append(card)
    st.session_state.deck.remove(card)


def total(turn):
    total_points = 0
    face_cards = ['K', 'Q', 'J']
    aces = 0
    for card in turn:
        if card in range(1, 11):
            total_points += card
        elif card in face_cards:
            total_points += 10
        else:
            aces += 1
    for _ in range(aces):
        if total_points > 10:
            total_points += 1
        else:
            total_points += 11
    return total_points


def reveal_dealerhand():
    if len(st.session_state.dealer_hand) == 2:
        return [st.session_state.dealer_hand[0], "X"]
    else:
        return st.session_state.dealer_hand


# Start the game if no cards dealt yet
if len(st.session_state.player_hand) == 0:
    for _ in range(2):
        deal_card(st.session_state.player_hand)
        deal_card(st.session_state.dealer_hand)

# Show current hands
st.subheader("Dealer's Hand")
st.write(reveal_dealerhand())

st.subheader("Your Hand")
st.write(st.session_state.player_hand)
st.write(f"Total: {total(st.session_state.player_hand)}")

# Buttons to hit or stay
if st.session_state.player_active and not st.session_state.game_over:
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Hit"):
            deal_card(st.session_state.player_hand)
            if total(st.session_state.player_hand) >= 21:
                st.session_state.player_active = False
                st.session_state.game_over = True
    with col2:
        if st.button("Stay"):
            st.session_state.player_active = False

# Dealer's turn logic
if not st.session_state.player_active and not st.session_state.game_over:
    while total(st.session_state.dealer_hand) < 17:
        deal_card(st.session_state.dealer_hand)
    st.session_state.dealer_active = False
    st.session_state.game_over = True

# Show final results if game over
if st.session_state.game_over:
    st.subheader("Final Hands")
    st.write(f"Dealer's Hand: {st.session_state.dealer_hand} (Total: {total(st.session_state.dealer_hand)})")
    st.write(f"Your Hand: {st.session_state.player_hand} (Total: {total(st.session_state.player_hand)})")

    player_total = total(st.session_state.player_hand)
    dealer_total = total(st.session_state.dealer_hand)

    if player_total == 21:
        st.success("Blackjack! YOU WIN!")
    elif dealer_total == 21:
        st.error("Blackjack! DEALER WINS!")
    elif player_total > 21:
        st.error("You Bust! DEALER WINS!")
    elif dealer_total > 21:
        st.success("Dealer Bust! YOU WIN!")
    elif player_total > dealer_total:
        st.success("YOU WIN!")
    elif player_total < dealer_total:
        st.error("You Lose! DEALER WINS!")
    else:
        st.warning("It's a Draw!")

    if st.button("Restart Game"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.experimental_rerun()
