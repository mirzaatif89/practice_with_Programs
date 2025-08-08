class rectangle:
    def __init__(self,height,width):
        self.height= height
        self.width=width
    def area1(self):
        
        area= self.height * self.width
        print("Your area of rectangular is",area)
    
    def perimitter(self):
        perimitter= 2*(self.height + self.width)
        print("your perimitter of rectengular is: " , perimitter)

    
object=rectangle(3,8) # enter height and width of your area

object.area1()
object.perimitter()