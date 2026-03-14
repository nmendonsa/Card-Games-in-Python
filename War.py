import random 
import time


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
    def shuffleacehigh(self):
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
                    value = 14
                
                
                
                plastic = Card(udeck[suite].suit,udeck[suite].cards[card],value)
                udeck[suite].cards[card] = "shuffled"
                self.deck.append(plastic)
                i += 1
def war():
    D = Deck()
    D.shuffleacehigh()
    War = []
    Player = []
    Dealer = []
    for i in range(0,len(D.deck)):
        if i % 2 == 0:
            Player.append(D.deck[i])
        else:
            Dealer.append(D.deck[i])
    while len(Player) != 0 and len(Dealer) != 0:
        print("       ")
        print("Dealer count " + str(len(Dealer)))
        print("Player count " + str(len(Player)))
        print("       ")
        print("you show")
        Player[0].read()
        time.sleep(1)
        print(" the dealer shows")
        Dealer[0].read()

        time.sleep(1)
        if Player[0].value > Dealer[0].value:
            Player.append(Dealer[0])
            Player.append(Player[0])
            Player.pop(0)
            Dealer.pop(0)
            if len(War) != 0:
                for i in range(0,len(War)):
                    War[i].read()
                    Player.append(War[i])
                    time.sleep(2)
                War.clear()


        elif Player[0].value < Dealer[0].value:
            Dealer.append(Dealer[0])
            Dealer.append(Player[0])
            Player.pop(0)
            Dealer.pop(0)
            if len(War) != 0:
                for i in range(0,len(War)):
                    Dealer.append(War[i])
                    War[i].read()
                    time.sleep(2)
                War.clear()
        elif Player[0].value == Dealer[0].value:

            for i in range (0,4):
                if i < len(Dealer) and len(Dealer) != 1:
                    War.append(Dealer[i])
                    Dealer.pop(i)
                if i < len(Player) and len(Player) != 1:
                    War.append(Player[i])
                    Player.pop(i)
        
    if len(Dealer) == 0:
        print("you win")
        print(len(Player))
    else:
        print("you lose")
        print(len(Dealer))

            
                



war()