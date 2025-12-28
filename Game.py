import random

class Player:
    def __init__(self, name : str, bet : int = 0):
        self.name = name
        self.bet = bet
        self.gain = 0
        self.hand = Hand()

class Hand:
    def __init__(self):
        self.cards = [Card]
        self.count = len(self.cards)
        self.value = 0
        for j in range(self.count):
            self.value += self.cards[j].value
        if self.value > 21:
            self.busted = True
        self.busted = False
    
    def add_card(self, card : Card = None):
        self.cards.append(card)

class Card:
    def __init__(self, suit, value):
        self.suit = suit
        self.value = value

    def __repr__(self):
        return f"{self.value} of {self.suit}"

class Deck:
    def __init__(self):
        suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        values = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        self.cards = [Card(suit, value) for suit in suits for value in values]
        self.size = 52

    def shuffle(self):
        random.shuffle(self.cards)

    def __repr__(self):
        return f"Deck of {self.count()} cards"

    def count(self):
        return len(self.cards)
    
    def deal_hand(self, hand_size):
        return self.deal(hand_size)

class Shoe:
    def __init__(self, size : int, cards : list = []):
        self.size = size
        self.cards = [Deck for i in range(size)]

    def deal(self, num):
        count = self.count()
        if count == 0 or count - num < 0:
            raise ValueError("All cards have been dealt")
        print(f"Going to remove {num} card(s) from deck") 
        return self.cards[0:2]
    
    def deal_card(self):
        return self.deal(1)[0]

def Game():
    nb_players = int(input("How many players ?")) + 1

    if nb_players > 6:
        raise ValueError("5 players max")
    elif nb_players < 2:
        raise ValueError("There must be at least 1 player")
    
    shoe = Shoe(6) #We initialize the shoe for the game (shoe of 6 decks)
    players = [Player(f"Player{i}",i) for i in range(nb_players)] #We initialize the players including the dealer

    for j in range(1, nb_players-1):
        players[j].name = input(f"Player{j}'s name ?")

    for k in range(1, nb_players-1):
        players[k].bet = int(input(f"Player{k}'s bet ?")) #We set the bet attribute for all players

    players[0].hand.add_card(shoe.deal_card) #Deal the dealer's card
    print(players[0].hand.cards)

    for l in range(1, nb_players-1):
        for m in range(2):
            players[l].hand.add_card(shoe.deal_card) #Deal all players their hand
    
    for n in range(1, nb_players-1):
        print(f"Player{n}'s turn.")
        print(f"You have {players[n].hand.count} for a total of {players[n].hand.value} your bet is {players[n].bet}.")
        print("Would you like to Hit (1), Stand (2), Double (3), or Split (4) ?")

        decision = int(input("Your decision ?"))
        if decision == 1:
            players[n].hand.add_card(shoe.deal_card)
            if players[n].hand.busted:
                print("You lost.")

        elif decision == 2:
            pass

        elif decision == 3:
            players[n].hand.add_card(shoe.deal_card)
            if players[n].hand.busted:
                print("You lost.")
            players[n].bet += players[n].bet
            print(f"You now have {players[n].hand.count} cards for a total of {players[n].hand.value} and your bet is now {players[n].bet}")
        
        elif decision == 4:
            pass #Too annoying to code
    
    while players[0].hand.value < 17:
        if players[0].hand.count == 2 and players[0].hand.cards[0].value == 'A' or players[0].hand.cards[1].value == 'A' and players[0].hand.cards[0].value == '5' or players[0].hand.cards[1].value == '5': #Dealer must hit on soft 17
            players[0].hand.add_card(shoe.deal_card)
        players[0].hand.add_card(shoe.deal_card)


    if players[0].hand.busted:
        print("Dealer busted, every players that haven't busted win")
        for i in range(1, nb_players -1):
            if not players[i].hand.busted and players[0].hand.value < 21:
                players[i].gain += players[i].bet
            elif not players[i].hand.busted and players[0].hand.value == 21:
                players[i].gain += 1.5 * players[i].bet
    
Game()