class fruit:
    def __init__(self, name, color, sweet_or_sour):
        self.name = name
        self.color = color
        self.sweet_or_sour = sweet_or_sour
apple = fruit('Apple', 'Red', 'Sweet')
print(apple.name)
print(apple.color)
print(apple.sweet_or_sour)
print("NEXT FRUIT -->")
lemon = fruit('Lemon', 'Yellow', 'Sour')
print(lemon.name)
print(lemon.color)
print(lemon.sweet_or_sour)