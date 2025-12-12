

class DiscountClass():
    def __init__(self):
        self.discount

    def setDiscount(self,discount):
        
        if int(discount) < 0:
            self.discount = 0
        self.discount = discount
        

    def getDiscountAmount(self)->float:
        return (self.price * self.discount) / 100