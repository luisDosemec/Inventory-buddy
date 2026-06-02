import re
from tabulate import tabulate
import random
import csv

class Product:
    states=["InStock","Lost","Saled","OnTheWay"]
    inStock=[]
    lost=[]
    saled=[]
    onTheWay=[]
    products=[]

    def __init__(self,name,units,x,y,z,reference=None,state="InStock",description=''):

        if not reference:
            self.reference=self.ref(name)
        else:
            self.reference=reference
        self.name = name
        self.units = int(units)
        self.x = int(x)
        self.y = int(y)
        self.z = int(z)
        self.state = state
        self.description = description
        self.listAdder(state)

    def clone(_name,units,x,y,z,reference=None,state="InStock",description=''):
        return Product(_name,units,x,y,z,reference,state,description)

    def ref(self,name):         #creates a reference for every product
        while True:
            number=random.randint(1,999)
            ref= f"{name[:3]}_{number:03}"
            lista={p.reference for p in self.products}
            if ref not in lista:
                return ref


    def listAdder(self,state):

        match state:
            case "InStock":
                 Product.inStock.append(self)
            case "Lost":
                 Product.lost.append(self)
            case "Saled":
                 Product.saled.append(self)
            case "OnTheWay":
                 Product.onTheWay.append(self)

        Product.products.append(self)


    @property
    def name(self):
        return self._name

    @name.setter
    def name(self,name):
        if not name:
            raise ValueError("Missing name")
        self._name = name


############

    def __str__(self):
        space=total_space(self.x,self.y,self.z,self.units)
        string_space=f"Total space in cubit meters: {space:.2f} m^3"
        string=("-"*60)+(
        f"\nPRODUCT: {self.name}\n"
        f"Reference: {self.reference}\n"
        f"{self.state}\n"
        f"Units: {self.units}\n"
        f"Dimensions: {self.x}x{self.y}x{self.z}  {string_space}\n"
        f"Description: {self.description}\n")+("-"*60)+("\n")

        return string

    @classmethod
    def print_inventory(cls,list_products=products):


        print(tabulate(
            [(p.reference,p.name, p.units, p.description,p.state) for p in list_products],
            headers=["Reference","Name", "Units", "Description","State"],
            tablefmt="grid")
        )

    @classmethod
    def occupeid(cls):
        space=0
        for p in cls.inStock:
            space+=total_space(p.x,p.y,p.z,p.units)
        return space

    @classmethod
    def delete(cls,ref,state):
        for p in Product.products:
            if p.reference == ref and p.state==state:
                Product.products.remove(p)
        match state:
            case "InStock":
                Product.inStock = [p for p in Product.inStock if p.reference != ref]  #comprehension remove the elements that match with ref
            case "Lost":
                Product.lost = [p for p in Product.lost if p.reference != ref]
            case "Saled":
                Product.saled = [p for p in Product.saled if p.reference != ref]
            case "OnTheWay":
                Product.onTheWay = [p for p in Product.onTheWay if p.reference != ref]
            case _:
                ...

###### CLASSS


########################          1111111111111111111111111111111111111111111111 ######################
def consult():
    ...
    menu=("\nCONSULT:\n\n"+
          "1. Consult by reference.\n"+
          "2. Consult by name\n"+
          "3. Consult by state\n"+
          "4. Complete inventory\n"+
          "5. Space Occupeid\n"+
          "6. Return\n\n"
          "Option: ")
    menu_1=("\nWrite de reference of the product example: aas_2345\n"+
            "Reference(xxx_###): ")
    menu_2=("\State:\n\n"+
          "1. InStock.\n"+
          "2. Lost.\n"+
          "3. saled\n"+
          "4. OnTheWay\n"+
          "5. Return\n\n"
          "Option: ")

    match option_Taker(menu):             ## Option in the submenu of Consult**
        case 1:
            search_ref(reference_taker(menu_1))
        case 2:
            similar, list=search_name(input("What is the name of the product: ").lower())
            if list and similar == False:
                Product.print_inventory(list)
                import_csv(list)
            elif similar == True:
                print("Similarities:")
                Product.print_inventory(list)
                import_csv(list)
            else:
                print("No results for that name")
        case 3:
            list=search_state(option_Taker(menu_2))
            Product.print_inventory(list)
            import_csv(list)
        case 4:
            Product.print_inventory()
            import_csv(Product.products)
        case 5:
            space=Product.occupeid()
            print(f"Total space occupaid in the warehouse (InStock): {space:.2f} m^3")
        case _:
            return

#

def search_ref(ref):
    lista=[]
    for p in Product.products:
        if p.reference == ref:
            lista.append(p)
    Product.print_inventory(lista)
    import_csv(lista)

#

def search_name(name):
    lista=[]
    similarities=False
    for p in Product.products:
        if p.name == name:
            lista.append(p)
    if not lista:
        for p in Product.products:
            if p.name[:3] == name[:3]:
                lista.append(p)
                similarities=True
    return (similarities,lista)

#
def search_state(option):
    lista=[]
    match option:
        case 1:
            lista=Product.inStock
        case 2:
            lista=Product.lost
        case 3:
            lista=Product.saled
        case 4:
            lista=Product.onTheWay
        case 5:
            ...
        case _:
            print("Wrong Option")
    return lista


def import_csv(list):
    match option_Taker("Do yo want to download the table:\n1. Yes\n2. No\n\nAns://"):
        case 1:
            with open("Doc-inventory.csv","w") as file:
                writer = csv.DictWriter(file,fieldnames=["ref","name","units","state","dimentions","description"])
                writer.writeheader()
                for p in list:
                    writer.writerow({"ref":p.reference,"name":p.name,"units":p.units,"state":p.state,"dimentions":f"{p.x}x{p.y}x{p.z}","description":p.description})
        case 2:
            ...
        case _:
            print("Invalid")






#################################              2222222222222222222222222222222222                 #####################################

def register_sale():                ######   It is made the supposition that must be in the inventory to register it as a saled
    inStock=False
    menu_1=("\nWrite de reference of the product example: aas_234\n"+
            "Reference(xxx_###): ")
    ref=reference_taker(menu_1)
    for p in Product.inStock:
        if p.reference == ref:
            j=Product.inStock.index(p)
            inStock=True
    if inStock:
        add_sale(j)
        return
    print("Reference not found")

##

def add_sale(j):
    print("Is this the product saled?:")
    print(Product.inStock[j])
    answer=input("1.Yes\n2.No\nA://")
    if answer != "1":
        return
    while True:
        units=option_Taker("How many units were saled?: ")
        if units <= Product.inStock[j].units:
            break
        else:
            print("Insuficient units in stock.")
    previous= Product.inStock[j].state
    Product.inStock[j].state="Saled"     ## to created correctly the new product
    NewProduct=Product.clone(**Product.inStock[j].__dict__)  ## cloned and object with the purpose of store it correctly in the differents arrays
    Product.inStock[j].state=previous
    if units >= Product.inStock[j].units:
        Product.delete(Product.inStock[j].reference,"InStock") #delete order
    else:
        Product.inStock[j].units-=units
    NewProduct.units=units
    print(f"\nSaled succesfully registered({units}  units), details: ")
    print(NewProduct)                     #Print the sale done, every sale is store separetly even though they have the same reference

#################################              3333333333333333333333333333333333                 #####################################
def add_units():
    onTheWay = inStock = products = False
    menu_1=("\nWrite de reference of the product example: aas_234\n"+
            "Reference(xxx_###): ")
    ref=reference_taker(menu_1)

    for p in Product.onTheWay:              #check where is the reference
        if p.reference == ref:
            i=Product.onTheWay.index(p)      #store the index to change later the objet
            onTheWay=True
    for p in Product.inStock:
        if p.reference == ref:
            j=Product.inStock.index(p)
            inStock=True
    for p in Product.products:
        if p.reference == ref:
            k=Product.products.index(p)
            products=True


    if onTheWay and not inStock:                              #Depending where is there is a different way to add values
        add_onTheWay(i)
        add_onTheWay_noOrder(i)                            #This catch when the user recognize the order and ref but the product to add is no relate with the order
        return
    if onTheWay:                              #Depending where is there is a different way to add values
        add_onTheWay(i,j)
        return
    if inStock:
        add_inStock(j)
        return
    if products:                       #use in the case that the has been saled or lost in the past
        add_using_ref(k,"InStock")
        return
    print("Reference not found")

##

def add_onTheWay(i,j=None):
    print("This is the product and this is an order that is coming:")
    print(Product.onTheWay[i])
    answer=input("Do you want to:\n"
    "1. Receive the order\n"
    "2. Add units no relate with that order\nA:// ")
    if answer != "1" and answer != "2":
        raise ValueError
    if answer == "2":
        if j == None:
            return
        else:
            add_inStock(j)
            return
    if j == None:
        Product.onTheWay[i].state="InStock"     ## to created correctly the next product
        NewProduct=Product.clone(**Product.onTheWay[i].__dict__)  ## cloned and object with the purpose of store it correctly in the differents arrays
        Product.onTheWay[i].state="OnTheWay"
    units=option_Taker("How many units arrieved?: ")
    if units >= Product.onTheWay[i].units:
        Product.delete(Product.onTheWay[i].reference,"OnTheWay") #delete order
        if j != None:
            Product.inStock[j].units+=units
        else:
            NewProduct.units=units
    else:
        Product.onTheWay[i].units-=units
        if j != None:
            Product.inStock[j].units+=units
        else:
            NewProduct.units=units
    print("\nOrder succesfully added details: ")
    if j != None:
        print(Product.inStock[j])
    else:
        print(NewProduct)
    raise ZeroDivisionError     # to avoid the system to access in the next function
#

def add_onTheWay_noOrder(i):
    Product.onTheWay[i].state="InStock"     ## to created correctly the next product
    NewProduct=Product.clone(**Product.onTheWay[i].__dict__)  ## cloned and object with the purpose of store it correctly in the differents arrays
    Product.onTheWay[i].state="OnTheWay"
    units=option_Taker("How many units arrieved?: ")
    NewProduct.units=units
    print(f"\nProduct succesfully added({units} new unidades), details: ")
    print(NewProduct)

#

def add_inStock(j):     ## just works if there is units in that state of that reference
    print("This is the product:")
    print(Product.inStock[j])
    answer=input("Do you want to:\n"
    "1. Add units\n"
    "2. Return\nA:// ")
    if answer != "1":
        return
    units=option_Taker("How many units arrieved?: ")
    Product.inStock[j].units+=units
    print(f"\n{units} units succesfully added, product details: ")
    print(Product.inStock[j])

#

def add_using_ref(k,estado):
    print("Is from this reference?:")
    print(Product.products[k])
    answer=input("1.Yes\n2.No\nA://")
    if answer != "1":
        return
    if estado == "InStock":
        units=option_Taker("How many units arrieved?: ")
    else:
        units=option_Taker("How many units were order?: ")
    previous= Product.products[k].state
    Product.products[k].state=estado     ## to created correctly the new product
    NewProduct=Product.clone(**Product.products[k].__dict__)  ## cloned and object with the purpose of store it correctly in the differents arrays
    Product.products[k].state=previous
    NewProduct.units=units
    if estado == "InStock":
        print(f"\nProduct succesfully added({units} new unidades), details: ")
    else:
        print(f"\nOrder succesfully register({units} new unidades), details: ")
    print(NewProduct)

#

def add_Product(name,estado=None):
    units = input("What is the units: ")
    while True:
        bool,dimentions = dimension_validator(input("What are the dimensions in cm? please write it in this format ##x##x## (example:8x30x40): "))
        if not bool:
            print("Invalid format try again")
        else:
            break
    description = input("What is the Description: ")

    if estado == None:
        product = Product(name,units,*dimentions,description=description)
        print("\nProduct succesfully added details: ")
    else:
        product = Product(name,units,*dimentions,state=estado,description=description)
        print("\nOrder succesfully added details: ")

    print(product)

#################################              444444444444444444444444444444444444                 #####################################

def register_order():
    onTheWay = products = False
    menu_1=("\nWrite de reference of the product example: aas_234\n"+
            "Reference(xxx_###): ")
    ref=reference_taker(menu_1)

    for p in Product.products:
        if p.reference == ref:
            k=Product.products.index(p)
            products=True

    for p in Product.onTheWay:              #check where is the reference
        if p.reference == ref:
            i=Product.onTheWay.index(p)      #store the index to change later the objet
            onTheWay=True


    if onTheWay:
        add_inOrder(i)
        return
    if products:
        add_using_ref(k,"OnTheWay")
        return
    print("Reference not found")

##

def add_inOrder(j):     ## just works if there is units in that state of that reference
    print("This is the product:")
    print(Product.onTheWay[j])
    answer=input("Do you want to:\n"
    "1. Add order\n"
    "2. Return\nA:// ")
    if answer != "1":
        return
    units=option_Taker("How many units were order?: ")
    Product.onTheWay[j].units+=units
    print(f"\n{units} units succesfully ordered, product details: ")
    print(Product.onTheWay[j])

#################################              555555555555555555555555555555555555                 #####################################

def inventory_lost():                                      #It just makes sense report the lost of something existing (inStock-orders)
    inStock=onTheWay=False
    menu_1=("\nWrite de reference of the product lost, example: aas_234\n"+
            "Reference(xxx_###): ")
    ref=reference_taker(menu_1)
    search_ref(ref)                     #print the data relate that ref

    for p in Product.onTheWay:              #check where is the reference
        if p.reference == ref:
            onTheWay=True
    for p in Product.inStock:
        if p.reference == ref:
            inStock=True
    match option_Taker("Is it a:\n1. Order lost\n2. Product in stock lost\nA//:"):
        case 1:
            if not onTheWay:
                print("Not found")
                return
            add_lost(ref,"OnTheWay")
        case 2:
            if not inStock:
                print("Not found")
                return
            add_lost(ref,"InStock")
        case _:
            print("Invalid option")

##

def add_lost(ref,estado):

    for p in Product.products:
        if p.reference == ref and p.state == estado:
            i=Product.products.index(p)

    Product.products[i].state="lost"
    NewProduct=Product.clone(**Product.products[i].__dict__)  ## cloned and object with the purpose of store it correctly in the differents arrays
    Product.products[i].state=estado
    while True:
        units=option_Taker("How many units are lost?: ")
        if units > Product.products[i].units:
            print("There weren't those units")
        else:
            break
    if units == Product.products[i].units:
        Product.delete(Product.products[i].reference,estado) #delete order
    elif units < Product.products[i].units:
        Product.products[i].units-=units
    NewProduct.units=units
    print("\nLost register, details: ")
    print(NewProduct)
    #raise ZeroDivisionError
#


###############################                          # """              Soport Functions            """

def option_Taker(text):       #handles the errors from the user
    while True:
        try:
                option = int(input(text))
                if option <= 0:
                    raise ValueError
        except ValueError:
                print("--No a valid option try again\n")
        else:
            return option

#

def total_space(x:int,y:int,z:int,units:int):
    total=x*y*z*units    #total space in cubit centimeters
    total=total/1000000
    return total

#

def reference_taker(text):
    while True:
        string=input(text)
        if  re.search(r"^[a-z1-9]{3}_{1}[0-9]{3}$",string,re.IGNORECASE):
            print("Valid")
            return string
        else:
            print("Invalid, put a valid 6 characters reference")

def dimension_validator(text):
    dimentions=[]
    if  matches := re.search(r"^([0-9]{1,3})x([0-9]{1,3})x([0-9]{1,3})$",text,re.IGNORECASE):
        dimentions=matches.groups()
        return True,dimentions
    else:
        return False,dimentions

#########################################                     Main   Function                                        #########################


def main():

    print("\nWELCOME TO THE INVENTORY SYSTEM\n")

    Product("guitar",20,120,50,15,state="OnTheWay",description="acustic guitar")
    Product("playstation5",30,50,30,40,state="Saled",description="3 games include, 1 tb, 8 cores")
    Product("tvsamsung",15,220,80,20,state="OnTheWay",description="65 inches, smart home")
    Product("frezzer",50,200,110,120,state="Saled",description="40 liters, energy saver")
    Product("dvd",100,12,34,50,state="InStock",description="new dvd hdmi + tdt")
    Product("guitar",40,110,30,50,state="InStock",description="electric guitar + speaker")
    Product("dvd",70,30,20,60,state="InStock",description="blu-ray 5 disc")
    Product("tvlg",20,100,70,30,state="InStock",description="32 inches smart tv")
    Product("watch",62,10,10,20,state="InStock",description="smart watch 15 hours")
    Product("smartPhone",190,20,20,10,state="Lost",description="android 15, 5g, 5 ram")

    while True:                                #MAIN MENU
        menu=("Do you want to:\n\n"+
        "1. Consult\n"+
        "2. Register a Sale\n"+
        "3. Add a product.\n"+
        "4. Register an Order\n"+
        "5. Mark inventory lost\n"+
        "6. Exit\n\n"
        "Option: ")


        match option_Taker(menu):
            case 1:
                consult()
            case 2:
                register_sale()
            case 3 | 4 as caso:
                while True:
                    name = input("\nWhat is the name: ").lower()
                    similar, list=search_name(name)
                    if  list:
                        print("By any change is any of this products:")
                        Product.print_inventory(list)
                        option= option_Taker("1.Yes\n2.No, It is a new product\n\n Answer: ")
                    else:
                        option=2
                    try:
                        match option:
                            case 1:
                                if caso == 3:
                                    add_units()
                                else:
                                    register_order()
                            case 2:
                                if caso == 3:
                                    add_Product(name)
                                else:
                                    add_Product(name,"OnTheWay")
                            case _:
                                raise ValueError("Invalid answer")
                    except ValueError:
                        s = input("\nWrong input data, Do you wanna try again? ('y' for yes or press any other key to exit.)")
                        if s != "y":
                            break
                        continue
                    except ZeroDivisionError:
                        break
                    else:
                        break

            case 5:
                inventory_lost()
            case 6:
                break
            case _:
                print ("--Option not found")


if __name__ == "__main__":
    main()

