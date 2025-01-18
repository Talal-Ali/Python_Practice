class Card:
    cardDeck = []
    def __init__(self,cardNumber, cardColor):
        self.__cardNumber = cardNumber
        self.__cardColor = cardColor
        
    def GetColor(self):
        return self.__cardColor
    def GetNumber(self):
        return self.__cardNumber
    def generateCard():
        Card.cardDeck.extend([Card(cardNumber= i + 1, cardColor= "red")for i in range (5)])
        Card.cardDeck.extend([Card(cardNumber= i + 1, cardColor= "blue")for i in range (5)])    
        Card.cardDeck.extend([Card(cardNumber= i + 1, cardColor= "yellow")for i in range (5)])
        
        
Card.generateCard()
for card in Card.cardDeck:
    print(f"Number: {card.GetNumber()}, Color: {card.GetColor()}")
    


class Hand(Card):
    def __init__(self, cardNumber, cardColor):
        firstCard = 0
        NumberCards = 5
        Cards 
