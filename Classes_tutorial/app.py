from classes.product.Digital import Digital
from classes.product.Physical import Physical



software = Digital(name='software',price=100)
apple = Physical(name='apple',price=200,weight=2.5)

apple.setDiscount(15)
software.setDiscount(10)

print(apple.getDescription())
print(apple.getDiscountAmount())
print("Final Price after tax and discount:",apple.getFinalPrice())
print("Tax Amount:",apple.calculateTax())

print(software.getDescription())
print("Final Price after tax and discount:",software.getFinalPrice())
print("Tax Amount:",software.calculateTax())





