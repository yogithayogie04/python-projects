name=input("enter your name:")
items=int(input("for list of items press 1:"))

print("Rice   Rs  20/kg")
print("Sugar  Rs  30/kg")
print("Salt   Rs  20/kg")
print("Oil    Rs  80/liter")
print("Paneer Rs  110/kg")
print("Magiee Rs  50/kg")
print("Boost  Rs  90/each")
print("Colgte Rs  85/each")

#rate for items
rate={"Rice":20,"Sugar":30,"Salt":20,"oil":80,"paneer":110,"magiee":50,"boost":90,"colgte":85}




for i in range(len(rate)):

        press=int(input("if you want to buy press 1 or 2 for exist:"))

        if press==1:
                items=input("enter your item:")
                quantity=int(input("enter quantity:"))
                totalamount=rate[items]*quantity
                price=rate[items]
                gst=price*5/100
                finalprice=totalamount+gst


                bill=input("can i bill the items yes or no:")
                if bill=="yes":
                        print("=============================kiran supermarket==============================================")
                        print("                                wanaparthy                                    ")
                        print(f"name: {name}                                                                  ")
                        print("---------------------------------------------------------------------------------------------")
                        print(f"sno            items             quantity             price")
                        print(f"0               {items}           {quantity}          {price}")
                        print(f"--------------------------------------------------------------------------------------------")
                        print(f"                                                                 totalamount: Rs {totalamount}")
                        print(f"gst amount                                                        Rs {gst}")
                        print("------------------------------------------------------------------------------------------------")
                        print(f"                                                                  final amount:Rs {finalprice}")
                        print("------------------------------------------------------------------------------------------------")
                        print("                                 Thanks for visiting                                             ")
                        print("--------------------------------------------------------------------------------------------------")
                else:
                        pass

        else:
                break



        