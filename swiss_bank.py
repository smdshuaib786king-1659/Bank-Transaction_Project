class swiss_bank:
    IFSCcode='SWISS1234'
    branch_code=123456
    loc="Marathalli"
    def __init__(self,name,mob_no,acc_no,bal,pin):
        self.name   =name
        self.mob_no =mob_no
        self.acc_no =acc_no
        self.bal    =bal
        self.pin    =pin
    def details(self):
        print(f'name   ={self.name}')
        print(f'mob_no ={self.mob_no}')
        print(f'acc_no ={self.acc_no}')
        print(f'bal    ={self.bal}')
    def checkbal(self):
        count=3
        while count!=0:
            print(f"you have {count} attempts")
            if self.take_password()==self.pin:
                print(f'Available balance is {self.bal}')
                print("transaction done")
                break
            else:
                print("invalid pin")
                count-=1
        else:
            print("try after 24 hours")
           
    def deposite(self):
        count=3
        while count!=0:
            print(f"you have {count} attempts")
            if self.take_password()==self.pin:
                money=int(input("enter the amount:"))
                if 100<=money<=20000:
                    if money%100==0:
                        self.bal+=money
                        print(f'money add sucessfully {self.bal}')
                        print("transaction done")
                        break
                    else:
                        print("check money denomination")
                else:
                    print("invalid amount")
            else:
                print("invalid pin")
                count-=1
        else:
            print("try after 24 hours")
    def withdrawn(self):
        count=3
        while count!=0:
            print(f'you have {count} attempts')
            if self.take_password()==self.pin:
                money=int(input("enter the amount:"))
                if 100<= money<=20000:
                    if money%100==0:
                        self.bal-=money
                        print(f'money debited sucessfully {self.bal}')
                        print("transaction done")
                        break
                    else:
                        print("check money denomination")
                else:
                    print("invalid amount")
            else:
                print("invalid pin")
                count-=1
        else:
            print("try after 24 hours")
    @staticmethod
    def take_password():
        password=int(input("enter the pin:"))
        return password
            
            
cust1=swiss_bank("shuaib",9390220334,123456,10000000,1010)
cust2=swiss_bank("abdul",9618191968,214365,20000000,2020)
cust3=swiss_bank("subhan",939059270939,654321,30000000,3030)

cust1.withdrawn()
