from datetime import datetime

users = []

class Bank:  ## Bank object
    
    @staticmethod
    def login(user_name,password) :  ## Login method
        
        if users:
            for user in users :
                if user['name'] == user_name and user['password'] == password :
                    return {'status':True,'data':user}
            else:
                return {'status':False,'data':None}              
        else:
            return {'status':False,'data':None}
                
    def signUp(self,name,email,password) :  ## SignUp Method
        user = {'name':name,'email':email,'password':password,'balance':0,'transaction':[]}
        users.append(user)
        Account(user).Ac_start()
              
class Account(Bank):  ##Account object for single person
    
    def __init__(self,dict):
        self.name = dict['name']
        self.email = dict['email']
        self.__balance = dict['balance']
        self.__password = dict['password']
        self.trasaction = dict['transaction']
    
    def View_balance(self):
        print(f'Your Account balance is {self.__balance}')
        return
    
    def Deposite(self,amt):  ##Method deposite Money
        if amt < 1 :
            print('Deposite Amount must greater than 0')
        else:
            self.__balance+=amt
            print(f'Rs : {amt} Deposite successfull in you Account')
            self.trasaction.append(f'Amount deposited at {datetime.now().strftime("%Y-%m-%d %H:%M:%S")} and the deposited amount is {amt} balance is : {self.__balance}')
            return
        print(f'Rs : {amt} Deposite failed in you Account')
        self.trasaction.append(f'Rs.{amt} Amount deposited failed {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}') 
        return
    
    def withdraw(self,amt): ##Method withdrawel Money
       
        if amt < 0 :
            print('Withdrawal amount greater than 0') 
        elif amt > self.__balance :
            print('Insuficient balance please enter correct balance') 
        else:
            self.__balance-=amt
            print(f'Rs : {amt} Withdrawel successfull in you Account')
            self.trasaction.append(f'Amount withdrawal at {datetime.now().strftime("%Y-%m-%d %H:%M:%S")} and the withdraval amount is {amt} balance is : {self.__balance}')
            return
        print(f'Rs : {amt} Withdrawel failed in you Account')
        self.trasaction.append(f'Rs.{amt} Amount withdrawel failed {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
        return
    
    def transfer_money(self,name):  ##Mehtod tranfering money
        try:
            amount = int(input('Enter amount to transfer : '))
            
            if amount > self.__balance:
                print('Insufficient fund')
            elif amount < 0 :
                print('Transfer amount must greater than 0')
            else:
                self.__balance-=amount
                print(f'Rs.{amount} transfered to {name} successfully')
                self.trasaction.append(f'Amount tranferred at {datetime.now().strftime("%Y-%m-%d %H:%M:%S")} Reciever : {name} and the transfer amount is {amount} balance is : {self.__balance}')
                return {'balance':amount,'transaction':f'Rs.{amount} recived from {self.name}'}
            print(f'Rs.{amount} transfer failed to {name} at {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
            return False 
        
        except ValueError as e :
            print(f'error : {e}')       
                        
                   
    
    def Ac_start(self):  ##After login this one handle all works
        while True:
          
            try:
                inp = int(input('Choose an option\n 1.View Account balance\n2.Deposite\n3.Withdraw\n4.Transfer Money\n5.Transaction HIstroy\n6.Logout\nEnter here : '))
                
                if inp == 1 :                   ##Print Account balance
                    print(f'Your Account balance is {self.__balance}')
                   
                elif inp == 2 : ## Deposite amount to balance
                    try:
                        amount = int(input('Enter amount to deposite : '))
                        for user in users:
                            if user['name'] == self.name :
                                self.Deposite(amount)
                                break
                                
                    except ValueError as e :
                        print(f'error : {e}')    
                
                elif inp == 3 :                     ##Withdrawel from account
                    try:
                        withdraw = int(input('Enter amount to withdraw : '))
                        
                        for user in users :
                            if user['name'] == self.name :
                                self.withdraw(withdraw)
                                break
                        
                    except ValueError as e :
                        print(f'error : {e}') 
                elif inp == 4 :                 ## Transfer amount to another accout
                    try:
                        name = input('Enter name to send money : ')
                        
                        for user in users :
                            if user['name'] == name and name != self.name:
                                data = self.transfer_money(name)
                                if data:
                                    user['balance'] += data['balance']
                                    user['transaction'].append(data['transaction'])
                                    break
                        else:
                            print('User not fund 404')        
                        
                    except ValueError as e :
                        print(f'error : {e}')
                                    
                elif inp == 5 :                     ##Printing transaction history
                    for tran in self.trasaction:
                        print(tran) 
                elif inp == 6 :
                    for user in users:
                        if user['name'] == self.name:
                            user['balance'] = self.__balance
                            user['transaction'] = self.trasaction
                    break                     
                    
            except ValueError as e :
                print(f'error : {e}')             
        
                        
             
def start():   ##Function to start the app
    while True:
        try:
            inp = int(input('Choose an option\n1.Login\n2.SignUp\n3.Exit\nEnter here : ')) 
        except ValueError as e:
            print(f'Invalid input : {e}') 
            start() 
        
        if inp == 1 :  ## Login proecess
            
            try:
                u_name = input('Enter your username to login : ')
                if not u_name[0].isdigit():
                    lpassword = input('Enter your password : ')
                else:
                    raise ValueError    
                
                output = Bank.login(u_name,lpassword)
                
                if output['status']:
                    Account(output['data']).Ac_start()
                else:
                    print('Message : User not found or invalid details')    
                
            except ValueError as e :
                print(f'error : Invalid valuse {e}')  
        
        if inp == 2 : ##Sign up process
            try:
                u_name = input('Enter your user name : ')
                if u_name[0].isdigit() or len(u_name) < 3 :
                    raise ValueError('First name is not digit or user name contains minimum 3') 
                email = input('Enter your email : ')
                if '@gmail' not in email :
                    raise ValueError('Enter correct email')
                password = input('Enter Password : ')
                if len(password) < 6 :
                    raise ValueError('Password must contains 6 characters')
                
            except ValueError as e :
                print(f'Error : {e}')
                
            Bank().signUp(name=u_name,email=email,password=password) 
                 
                  
        if inp >= 3 :  ## App exit
            print('Exit button clicked')  
            break 
                 
start() ##App Starter




                   
        
        











