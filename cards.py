import random

cards_symbols = ["A","2","3","4","5","6","7","8","9","10"]
special_symbols = ["J","Q","K"]

def create_shuffle_deck():
    deck = []
    
    for _ in range(4):
        for index, symbol in enumerate(cards_symbols, start=1):
            card = {symbol:index}
            deck.append(card)
    
        for symbol in special_symbols:
            card = {symbol:10}
            deck.append(card)
        
    random.shuffle(deck)    
    return deck

def deal_card(deck: list):
    return deck.pop()

def create_hand(deck: list):
    hand = []
    
    for _ in range(2):
        hand.append(deal_card(deck))    
   
    return hand

def calculate_hand(hand: list):
    total = 0
    aces = 0
    
    for card in hand:            
        for symbol, rank in card.items():
            total += rank
            
            if symbol == "A":
                aces += 1
            
    if aces > 0 and total + 10 <= 21:
        total += 10
                    
    return total

def player_turn(deck: list):
    player_hand = create_hand(deck)
    
    symbols = []
    
    for card in player_hand:
        for symbol in card:
            symbols.append(symbol)
            
    total = calculate_hand(player_hand)
            
    print(f"\nYour hand: {",".join(symbols)} | Total: {total}")
            
    while total < 21:
        player_choice = input(f"""
Draw or stand? [d/s]: """).strip().lower()
        
        if player_choice == "d":
            card = deal_card(deck)
            
            player_hand.append(card)
            
            for symbol in card:
                symbols.append(symbol)
                print(f"\nYou drew: {symbol}")
            
            total = calculate_hand(player_hand)
            print(f"Your hand: {",".join(symbols)} | Total: {total}")
            
            if total == 21:
                return player_hand, total
            
            continue
            
        elif player_choice == "s":
            return player_hand, total
        
        else:
            print("\nChoice must be d/s only")
            continue
    
    print("\nYou busted!")
    return player_hand, total      
        
def computer_turn(deck: list):
    computer_hand = create_hand(deck)
    
    symbols = []
    
    for card in computer_hand:
        for symbol in card:
            symbols.append(symbol)
    
    total = calculate_hand(computer_hand)
    
    print("\nComputer's turn")
    print(f"\nComputer's hand: {",".join(symbols)} | Total: {total}")
    
    while total <= 17:
        card = deal_card(deck)
        
        for symbol in card:
            symbols.append(symbol)
            print(f"\nComputer draws: {symbol}")
            
        computer_hand.append(card)
        total = calculate_hand(computer_hand)    
        
        print(f"Computer's hand: {",".join(symbols)} | Total: {total}")        
    
    return computer_hand, total
        
def determine_winner(player_hand, computer_hand):
    player_total = calculate_hand(player_hand)
    computer_total = calculate_hand(computer_hand)
    
    if computer_total > 21:
        return "player"
    else:
        if player_total > computer_total:
            return "player"
        elif computer_total > player_total:
            return "computer"
        else:
            return "draw"
        
def play_game():
    deck = create_shuffle_deck()
    
    player_hand, player_total = player_turn(deck)
    
    
    if player_total > 21:
        print("\nnFinal score: You: {player_total} | Computer: -- ")
        return "You lose"
        
    computer_hand, computer_total = computer_turn(deck)

    result = determine_winner(player_hand,computer_hand)
        
    print(f"\nFinal score: You: {player_total} | Computer: {computer_total}")
    
    if result == "player":
        return "You win!"
    elif result == "computer":
        return "Computer wins!"
    else:
        return "draw"
        
    
print(play_game())
    