import random

class Cards:

    def __init__(self):
        self.cards = []
        self.suit = " "
    def __init__(self,suit):
        self.cards = ["Ace","2","3","4","5","6","7","8","9","10","Jack","Queen","King"]
        self.suit = suit

class Card:
    def __init__(self):
        self.card = " "
        self.suit = " "
    
    def __init__(self,suit,card,value):
        self.card = card
        self.suit = suit
        self.value = value 
    
    def read(self):
        print(self.card + " of " + self.suit)

    
class Deck:
    def __init__(self):
       h = Cards("Hearts")
       s = Cards("Spades")
       d = Cards("Diamonds")
       c = Cards("Clubs")
       self.cards = [h,s,d,c]
    def shuffle(self):
        udeck = self.cards
        self.deck = []
        value = 0
        i = 0
        while i < 52:
            suite = random.randint(0,3)
            card = random.randint(0,12)
            if udeck[suite].cards[card] != "shuffled":
                if udeck[suite].cards[card] != "King" and udeck[suite].cards[card] != "Queen" and udeck[suite].cards[card] != "Jack" and udeck[suite].cards[card] != "Ace":
                    value = int(udeck[suite].cards[card])
                elif udeck[suite].cards[card] == "King":
                    value = 13
                elif udeck[suite].cards[card] == "Queen":
                    value = 12
                elif udeck[suite].cards[card] == "Jack":
                    value = 11
                elif udeck[suite].cards[card] == "Ace":
                    value = 1
                
                
                
                plastic = Card(udeck[suite].suit,udeck[suite].cards[card],value)
                udeck[suite].cards[card] = "shuffled"
                self.deck.append(plastic)
                i += 1
               
def blackjack():
    D = Deck()
    D.shuffle()
    Deckpointer = 4
    Hit = False
    Stand = False
    Playersum = 0
    Playerhand = []
    Dealerhand = []
    Dealersum = 0
    Player = False
    Dealer = False
    Playersum = D.deck[0].value + D.deck[1].value
    Dealersum = D.deck[2].value + D.deck[3].value
    Playerhand.append(D.deck[0])
    Playerhand.append(D.deck[1])
    Dealerhand.append(D.deck[2])
    Dealerhand.append(D.deck[3])
    for i in Playerhand:
        i.read()
    while Player == False and Dealer == False:
        while Playersum <= 21 and Stand == False:
            
    

blackjack()
