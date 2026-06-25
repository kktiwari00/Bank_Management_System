import json
import random
import string
from pathlib import Path



class Bank:
    database = 'data.json'
    data = []
    
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("no such files exist")        
    except Exception as err:
        print(f"an axecution occured as {err}")
    
    @classmethod
    def _update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data))
    
    @classmethod
    def _accountgenerate(cls):
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        spchar = random.choices("!@#$%^&*",k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)
            
    
        
    
    def Createaccount(self):
        info = {
            "name": input("Tell your name:- "),
            "age": int(input("Tell your Age:- ")),
            "emai": input("Tell your Email:- "),
            "pin": int(input("tell your pin:- ")),
            "accountNo.": Bank._accountgenerate(),
            "balence": 0
        }
        if info['age'] < 18 or len(str(info['pin'])) !=4:
            print("sorry you cannot create your account")
        else:
            print("account has been created successfully")
            
            for i in info:
                print(f"{i} : {info[i]}")
            print("please note down your account number")
            
            Bank.data.append(info)
            
            Bank._update()
        
            
    def Depositmoney(self):
        accnumber = input("please tell your account number: ")
        pin  = int(input("please tell your pin as well: "))
        
        
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i ['pin'] == pin]
        
        if  userdata == False:
            print("sorry no data found")
            
        else:
            amount = int(input("How much you want to deposit: "))
            if amount > 10000 or amount < 0:
                print("sorry the amount is too much you can deposit below 10000 and above 0")
            else:
                userdata[0]['balence'] += amount
                Bank._update()
                print("amount deposited succesfully")
    
    def Withdrawmoney(self):
        accnumber = input("please tell your account number: ")
        pin  = int(input("please tell your pin as well: "))
        
        
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i ['pin'] == pin]
        
        if  userdata == False:
            print("sorry no data found")
            
        else:
            amount = int(input("How much you want to withdraw: "))
            if userdata[0]['balence'] < amount:
                print("sorry you don't have enough balance")
           
            else:
                userdata[0]['balence'] -= amount
                Bank._update()
                print("amount withdrawn succesfully")
    
    
    def showdetails(self):
        accnumber = input("please tell your account number: ")
        pin  = int(input("please tell your pin as well: "))
        
        
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i ['pin'] == pin]
        print("your information are \n\n\n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")
            
    def updatedetails(self):
        accnumber = input("please tell your account number: ")
        pin  = int(input("please tell your pin as well: "))
        
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i ['pin'] == pin]
        
        if userdata == False:
            print("No such user found")
        else:
            print("you can not change the age,account number and balence")
            
            print("Fill the details for change or leave it empty if no change")
            newdata = {
                "name": input("please tell new name or press enter: "),
                "emai": input("please tell new email or press enter to skip: "),
                "pin": input("please tell new pin or press enter to skip: ")
            }
            
            if newdata['name'] == "":
                newdata['name'] = userdata[0]['name']
            if newdata['emai'] == "":
                newdata['emai'] = userdata[0]['emai']
            if newdata['pin'] == "":
                newdata['pin'] = userdata[0]['pin']
            
            newdata['age'] = userdata[0]['age']
            
            newdata['accountNo.'] = userdata[0]['accountNo.']
            newdata['balence'] = userdata[0]['balence']
            
            if type(newdata['pin'])== str:
                newdata['pin'] = int(newdata['pin'])
            
            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]
            
            Bank._update()
            print("details updated successfully")

    def Delete(self):
        accnumber = input("please tell your account number: ")
        pin  = int(input("please tell your pin as well: "))
        
        
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i ['pin'] == pin]
        
        if userdata == False:
            print("sorry no such data exists")
        else:
            check = input("press yif you want to delete the account or press n")
         
        if check == 'n' or check == 'N':
            print("account deletion cancelled") 
        else:
              index = Bank.data.index(userdata[0])
              Bank.data.pop(index)
              print("account deleted successfully")
              Bank._update()
        
            
        

    
user = Bank()
print("Press 1 for creating an account")
print("Press 2 for Depositing the money in the bank ")
print("Press 3 for withdrawing the money ")
print("Press 4 for details ")
print("Press 5 for updating the details ")
print("Press 6 for deleting your account")

check = int(input("tell your response :- "))

if check == 1:
    user.Createaccount()
    
if check == 2:
    user.Depositmoney()

if check == 3:
    user.Withdrawmoney()
    
if check == 4:
    user.showdetails()

if check == 5:
    user.updatedetails()
    
if check == 6:
    user.Deleteaccount()