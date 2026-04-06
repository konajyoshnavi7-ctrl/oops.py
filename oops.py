#oops
#a class contains attributes or variables and methods and functions that can manuplate the data
#a class is the blue print of an object
#an object is an intation of a class
#methods or functions define inside the body of the class
#oops syntax
#syntax
'''class classname():
    name="codegnan"
    year=2018
    place="vj"
    def fname(method):
        print(statments...)
a=classname()
print(dir(a))
a.fname()'''

#class declaration
'''class Details():
    name="jyoshnavi"
    year=2026
    place="viz"
    def display(self):
        print(self.name,self.year,self.place)
a=Details()
print(dir(a))
a.display()'''

#object instantiation
'''class Details():
    def data(self,name,year,place):
        self.name=name
        self.year=year
        self.place=place
    def display(self):
        print(self.name,self.year,self.place)
a=Details()
a.data("junnu","20","viz")
a.display()
a=Details()
a.data("taruni","20","vij")
a.display()'''

#CLASS DECLARATION
'''class Details():
    def __init__(self,name,year,place):
        self.name=name
        self.year=year
        self.place=place
    def display(self):
        print(self.name,self.year,self.place)
a=Details("junnu",20,"viz")
a.display()'''

class Details():
    def __init__(self,name,year,place):
        self.name=name
        self.year=year
        self.place=place
    def display(self):
        print(self.name,self.year,self.place)
a=Details(input("enter the name"),int(input("enter the year")),input("enter the place"))
a.display()






















