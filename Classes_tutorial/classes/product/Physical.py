import sys
import os



from classes.abstract.Product import Product
from classes.trait.DiscountTrait import DiscountClass



class Physical(Product,DiscountClass):
    def __init__(self,name,price,weight):
        super().__init__(name,price)
        self.taxValue = 10
        self.weight = weight

    def calculateTax(self)->float:
        return ((self.price) * (self.taxValue) / 100)
    
    def getFinalPrice(self)->float:
        self.discount = self.getDiscountAmount()
        return self.price-(self.discount + self.calculateTax())
    
    def getDescription(self)->str:
        return f"Physical Product: {self.name}, Price: {self.price}, weight: {self.weight}kg" 
    

    def getTax(self)-> float:
        return self.taxValue
    
