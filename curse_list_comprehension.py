
print(__name__)

import pprint as prettyprint 
#bonitA
#bastate/meio que

list=[]
for c in range(0,10):
    list.append(c)

#print(list)

list01=[1 for number in range(0,10)]
#print(list01)

list_number= [number for number in range(0,10)]

list02=[number *2 for number in range(0,21)]

#print(list_number)

#print(list02)

estoque = [
    {"product": "Monitor 24'", "price": 50.00},
    {"product": "Teclado Mecânico", "price": 20.0},
    {"product": "Mouse Gamer", "price": 15.00},
    {"product": "Headset USB", "price": 21.00},
    {"product": "Webcam 1080p", "price": 5.00}
]

list_product=[
    product for product in estoque
]

new_products = [
    {**product, 'price': product['price'] * 1.05} 
    #aumente o valor do product['price'] em 1.05
    if product["price"] > 20 else {**product}
    #se o product["price"] for maior que 20
    for product in estoque
]
#print(list_product)

#print(new_products)

prettyprint.pprint(new_products, sort_dicts=False, width=40)