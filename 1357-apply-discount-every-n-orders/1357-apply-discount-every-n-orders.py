class Cashier:
    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.price = {}
        for i in range(len(products)):
            self.price[products[i]] = prices[i]
        self.customer = 0
    
    def getBill(self, product, amount):
        self.customer += 1
        total = 0
        for i in range(len(product)):
            total += self.price[product[i]] * amount[i]
        if self.customer % self.n == 0:
            total = total * (100 - self.discount) / 100.0
        return total






 

        







        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)