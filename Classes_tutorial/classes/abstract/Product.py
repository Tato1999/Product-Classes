from abc import ABC, abstractmethod


class Product(ABC):
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price
        self.CURRENNCY = "USD"

    def getName(self)-> str:
        return self.name
        

    def getPrice(self) -> float:
        return self.price
    
    @abstractmethod
    def calculateTax(self) -> float:
        pass
    @abstractmethod
    def getFinalPrice()-> float:
        pass
    @abstractmethod
    def getDescription()-> str:
        pass

