import sys
import os



from classes.abstract.Product import Product
from classes.trait.DiscountTrait import DiscountClass



class Digital(Product,DiscountClass):
    def __init__(self,name,price):
        super().__init__(name,price)
        self.taxValue = 10

    def calculateTax(self)->float:
        return ((self.price) * (self.taxValue) / 100)
    
    def getFinalPrice(self)->float:
        self.discount = self.getDiscountAmount()
        return self.price-(self.discount + self.calculateTax())
    
    def getDescription(self)->str:
        return f"Digital Product: {self.name}, Price: {self.price}" 
    

    def getTax(self)-> float:
        return self.taxValue
    
