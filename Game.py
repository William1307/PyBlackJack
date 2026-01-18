import random

class Player:
    def __init__(self, name : str, bet : int = 0):
        self.name = name
        self.bet = bet
        self.gain = 0
        self.hand = Hand()
    
    def __repr__(self):
        return f"{self.name} bet {self.bet}"

class Hand:
    def __init__(self):
        self.cards = []
        self.count = len(self.cards)
        self.value = 0
        for card in self.cards:
            self.value += card.value
    
    def add_card(self, card):
        self.cards.append(card)
        self.count = len(self.cards)
        for card in self.cards:
            self.value += card.value
    
    def has_busted(self):
        return self.value > 21
    
class Card:
    def __init__(self, suit : str, value):
        self.suit = suit
        self.value = value

        if value in ['J', 'Q', 'K']:
            self.value = 10
        elif value == 'A':
            self.value = 11
        else:
            self.value = int(value)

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

    def count(self):
        return len(self.cards)
    
    def __repr__(self):
        return f"Deck of {self.count()} cards"

class Shoe:
    def __init__(self, size : int):
        self.cards = []
        self.size = len(self.cards)//52

        for i in range(size):
            deck = Deck()
            for card in deck.cards:
                self.cards.append(card)
        random.shuffle(self.cards)

    def deal_card(self):
        if len(self.cards) == 0:
            raise ValueError("All cards have been dealt")
        print(f"Going to remove 1 card from deck") 
        return self.cards.pop()

    def __repr__(self):
        return f"Shoe of {self.size} decks and {len(self.cards)%52} extra cards"

def inser_to_ith_position(input_list : list, element, index : int):
    temp_list = []
    for i in range(len(input_list)):
        if i == index:
            temp_list.append(element)
        temp_list.append(input_list[i])
    input_list = temp_list

def Game():
    nb_players = int(input("How many players ?")) + 1

    if nb_players > 6:
        raise ValueError("5 players max")
    elif nb_players < 2:
        raise ValueError("There must be at least 1 player")
    
    shoe = Shoe(6) #We initialize the shoe for the game (shoe of 6 decks)
    players = [Player(f"Player{i}",i) for i in range(nb_players)] #We initialize the players including the dealer

    for j in range(1, nb_players):
        players[j].name = input(f"Player{j}'s name ?")

    for k in range(1, nb_players):
        players[k].bet = int(input(f"Player{k}'s bet ?")) #We set the bet attribute for all players

    players[0].hand.cards.append(shoe.deal_card()) #Deal the dealer's card
    players[0].hand.cards.append(shoe.deal_card())

    print(players[0].hand.cards[0])

    for i in range(1, nb_players):
        players[i].hand.add_card(shoe.deal_card()) #Deal all players their hand
        print(f"Player{i}'s hand : {players[i].hand.cards[0]}")

    for n in range(1, nb_players):
        decision = -1
        while decision == -1:
            print(f"Player{n}'s turn.")
            print(f"You have {players[n].hand.count} cards for a total of {players[n].hand.value} your bet is {players[n].bet}.")
            print("Would you like to Hit (1), Stand (2), Double (3), or Split (4) ?")

            decision = int(input("Your decision ?"))

        if decision is str:
            raise ValueError("Decision must be 1,2,3 or 4")

        if decision == 1: #Hit
            players[n].hand.add_card(shoe.deal_card())
            if players[n].hand.has_busted():
                print("You lost.")

        elif decision == 2: #Stand 
            pass

        elif decision == 3: #Double 
            players[n].hand.add_card(shoe.deal_card())
            if players[n].hand.has_busted():
                print("You lost.")
            players[n].bet += players[n].bet
            print(f"You now have {players[n].hand.count} cards for a total of {players[n].hand.value} and your bet is now {players[n].bet}")
        
        elif decision == 4: #split
            pass #Too annoying to code
    
    print(players[0].hand.cards[1])

    while players[0].hand.value < 17:
        players[0].hand.add_card(shoe.deal_card())
        print(players[0].hand.cards[-1])

    if players[0].hand.has_busted():
        print("Dealer busted, every players that haven't busted win")
        for i in range(1, nb_players -1):
            if players[i].hand.value < 21:
                players[i].gain += players[i].bet
            elif players[i].hand.value == 21:
                players[i].gain += 1.5 * players[i].bet
    
    elif players[0].hand.value == 17:
        for i in range(1,nb_players):
            if players[i].hand.value > 17:
                players[i].gain += players[i].bet
                print(f"Plyer{i} wins")
            else:
                print(f"Player{i} looses")

    for player in players:
        print(f"player {i} bet {players[i].bet} and gained {players[i].gain}")

Game()