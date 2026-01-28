# syntax
# class classname():
        # class body
        # attributes
        # methods


# 1.class
#class person_details(): # classname
#    user = "nikhil"   # attributes
#    user_id = 1234    # attributes
#    def details(self,):#methods
#        print(f"working at MNC company {self.user}")
#    def details_2(self,):#methods
#        print(f" he runs ABC company is was {self.user_id}")
#        self.details()    
        
# 2.object
#syntax       
# objname = classname()
#nikhil_jagga = person_details()
#nikhil_jagga.details()
#nikhil_jagga.details_2()     
#print(nikhil_jagga.user)
#print(nikhil_jagga.user_id)


#user = "vasu"
#def sample(a):
#    print("sample statement")
#    print(user)
#sample(100)    


#sample code for phone

#class feature_phone():
#    bn = "nokia"
#    colour = "white"
#    model = "2015"
#    def calling(self,):
#        print(f"you are calling from.....{self.bn}")
#    def messaging(self,mn):
#        print(f"message sent successfully...{mn}")   
        
# syntax
#objname= classname()
#nokia = feature_phone()
#nokia.calling()
#nokia.messaging(1234567890)





#class feature_phone():
#    def __init__(self,bn,colour,model):
#        self.bn = bn
#        self.colour = colour
#        self.model = model
#    def calling(self,):
#        print(f"you are calling from.....{self.bn}")
#    def messaging(self,mn):
#        print(f"message sent successfully...{mn}")   
        
        
#nokia = feature_phone("nokia","white",2012) 
##nokia.calling()
#nokia.messaging(1234567890)  


#apple = feature_phone("xr","black",2020)
#apple.calling()
#apple.messaging(6309391636)


#class feature_phone():
#    def __init__(self,bn,colour,model):
#        self.bn = bn
#        self.colour = colour
#        self.model = model  
#    def calling(self,):
#        print(f"you are calling from.....{self.bn}")
#    def messaging(self,mn):
#        print(f"message sent successfully...{mn}")   
#class smartphone(feature_phone):
#    def browsing(self,browser):
#        print(f"you are browsing internet {browser}...")      
#obj = smartphone("nokia","white",2020)   
#obj.calling()
#obj.messaging(123455)
#obj.browsing("goggle")

#################################################################################

# polymorphism

#1. polymorphism --> implementing same thing in different forms

# 1. operator overloading
# (+)
#a = 10
#b = 20
#print(a+b)

#a = "nikhil"
#b = "jagga"
#print(a+b)


# 2. method over loading # method name should be same

#class calculator():
#        def add(self,a,b):
#                print(a,b)
#        def add(self,a,b,c):
#                print(a,b,c)        
#obj = calculator()
#obj.add(10,10)
#obj.add(10,10,10)



#class calculator():
#        def add(self,a=None,b=None,c=None):
#                print(a,b,c)
#obj = calculator()
#obj.add(10,10,10)
#obj.add(10,10)
#obj.add(10)
#obj.add() 
#obj.add("nikhil","jagga","rocky")
#obj.add("nikhil","jagga")
#obj.add("nikhil")
#obj.add()  


# method overriding --> method name should be same arguments should be same length


#class gfather():
#        def details(self,):
#                print(f"this is gfather class")
                
                
#class father(gfather):
#        def details(self,):
#                print(f"this is father class")
#                super().details()
#obj = father()
#obj.details()



#public
#protect _
#private __


#class gfather():
#        def __init__(self,a):
#                self._a = a
#                print(f"this is base class {a}")
#class father(gfather):
#        def display(self):
#                print(f"this is father dervied class{self._a}")   

#obj = father("100cr")
#obj.display()

# 1.abstract class --> class which contain abstract methods is called abstract class
# 2.abstract method --> the method which is having only declaration but not the definition is called abstract method (hiding the implementation)
# class which does not have abstract method is called concrete class
# concrete class  --> class without abstract methods
# object cannot create for abstract class
# object can create only concrete classes
# To create abstract classes in Python, you can use the abc (Abstract Base Classes) module



#from abc import ABC,abstractmethod
#class abstract_demo(ABC):
#        @abstractmethod   
#        def display(self,):
#            pass
#        @abstractmethod
#        def display2(self,):
#            pass

#class demo(abstract_demo):
#        def display(self,):
#               print(f"implement done")
#        def display2(self):
#                print(f"implementation 2 done")  
                   
#obj=demo()
#obj.display()
#obj.display2()      


#from abc import ABC,abstractmethod
#class payment(ABC):
#        @abstractmethod
#        def payment(self,):
#                pass
#class gpay(payment):
#        def payment(self):
#                print(f"payment done via gpay")
#class phonepe(payment):
#        def payment(self):
#                print(f"payment done via phonepe")
#class cred(payment):
#        def payment(self):
#                print(f"payment done via cred")
#        def payment2(self):
#                print(f"cashback received 1")
                        
                
                
                
#obj = phonepe()
#obj.payment()

#obj2 = gpay()
#obj2.payment()   

#obj3 = cred()
#obj3.payment()
                                                     


                    
                             



     
     



        


