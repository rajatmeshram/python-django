class BikeShop:
    def __init__(self,stock):
        self.stock = stock;
    def displayBike(self):
        print('Total Bikes',self.stock);

    def rentBike(self,q):
        if q < 0:
            print('enter positive value')

        elif q> self.stock:
            print('enter value greater than stock')

        else:
            self.stock =  self.stock -q
            print('Total price',q*100)
            print('Total Bikes', self.stock);
while True:
    obj = BikeShop(100)
    uc = int(input('''
    1 display Stock
    2 rent a bike
    3 exit
    
    '''))
    if uc == 1:
        obj.displayBike()
    elif uc == 2:
        n = int(input('''Enter Quantity'''))
        obj.rentBike(n)
    else:
        break;