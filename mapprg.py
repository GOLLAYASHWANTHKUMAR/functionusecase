qty=[12,23,34,3,]
price=[133,344,444,233]
price_qty=map(lambda x,y:x*y,qty,price)
print(list(price_qty))