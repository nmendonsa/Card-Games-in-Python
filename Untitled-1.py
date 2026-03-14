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
def lazy(value):
    if value > 10:
        return 10
    else:
        return value
def blackjack():
    D = Deck()
    D.shuffle()
    Deckpointer = 4
    Hit = False
    Stand = False
    Playersum = 0
    Playerhand = []
    Dealerhand = []
    Index = 2
    Dealersum = 0
    Player = False
    Dealer = False
    Playersum = lazy(D.deck[0].value)
    Dealersum = lazy(D.deck[1].value)
    Playerhand.append(D.deck[0])
    Dealerhand.append(D.deck[1])
    for i in Playerhand:
        i.read()
    print("  ")
    while Player == False and Dealer == False:
        while Playersum <= 21 and Stand == False:
            print("Player sum is " + str(Playersum))
            yn = input("Hit or Stand y/n: " )
            if yn == "y":
                D.deck[Index].read()
                Playersum += lazy(D.deck[Index].value)
                Index += 1
            elif "n":
                Stand = True
                
                print("you stand")
            else:
                print("please enter valid input")
            print("       ")
        if Playersum > 21:
            print("Dealer Wins")
            return False
        Stand = False
        print("Dealer Hand")
        for i in Dealerhand:
            i.read()
        print("this is Dealersum " + str(Dealersum))
        time.sleep(1)
        while Dealersum <= 21 and Stand == False:
            if Dealersum >= Playersum:
                Stand = True
            else:
                time.sleep(2)
                print("       ")
                print("Dealer hits...")
                D.deck[Index].read()
                Dealersum += lazy(D.deck[Index].value)
                Dealerhand.append(D.deck[Index])
                Index += 1
                
                print("this is Dealersum " + str(Dealersum))
                
                time.sleep(2)
        if Dealersum > 21:
            print("       ")
            print("Player Wins")
            return True 
        print("  ")
        time.sleep(1)
        if Dealersum > Playersum:
            print("       ")
            print("Dealer Wins")
            Dealer = True
            print("this is Dealersum " + str(Dealersum))
            print("this is Playersum " + str(Playersum))
            for i in Dealerhand:
                 i.read()
            return False 
            
        elif Playersum > Dealersum:
            print("       ")
            print("PLayer wins")
            print("this is Dealersum " + str(Dealersum))
            print("this is Playersum " + str(Playersum))
            return True 
        else:
            print("it's a tie")
            tie = 12
            return tie 


def casino():
    Player = 500
    blackj = True
    Player -= 100
    Win = 100
    mult = 1
    while blackj == True:
        print("this is your money")
        print(Player)
        print("   ")
        print("this your winnings")
        Win = Win * mult 
        print(Win)
        if Player <= 0 and Win == 0:
            print("you're broke!")
            return
        yn = input("Bet or leave: y/n")
        if yn == "y":
            if Win == 0:
                Win = 100
                Player -= 100
            bet = blackjack()
            if bet == True:
                mult += 1
                print("you win")
                
            elif bet == False:
                print("you lose")
                mult = 1
                Win = 0
            else:
                mult = mult
                print("huh")
        else:
            Player += (Win)
            Win = 0
            print("continue? y/n")
            yes = input()
            if yes == "n":
                return
            else:
                pass 



casino()