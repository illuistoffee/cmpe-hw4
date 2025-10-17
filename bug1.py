# TODO: there's code missing in one or more lines below
class Circle():
    def __init__(self, x,  y, size):
        super().__init__()
        self.x = x
        self.y = y
        self.size = size

    def draw(self):
        return f"""({self.x}, {self.y})\n{self.size}
            , - ~ ~ ~ - ,
        , '               ' ,
      ,                       ,
     ,                         ,
    ,                           ,
    ,                           ,
    ,                           ,
     ,                         ,
      ,                       ,
        ,                  , '
           ' - , _ _ _ , '
    """
    def shape(self):
        return f"This is a circle"



def main():
    c = Circle(1, 2, 3)
    print(c.shape())
    print(c.draw())

main()
