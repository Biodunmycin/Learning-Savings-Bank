import os
import pickle


#name our DAT file
DATA_FILE = "bank_accounts.dat"

#load our data file
def load_accounts():
	try: 
		with open(DATA_FILE, 'rb') as f:
			return pickle.load(f) 
	except (FileNotFoundError, EOFError):
			return{}	
#  save our accounts
def save_accounts(accounts):
	with open(DATA_FILE, 'wb') as f:
		pickle.dump(accounts, f)
#clear the screen
os.system("clear")

class BankAccount:
	#create initialization function
	def __init__(self, account_number: str, owners_name: str, password: str, balance: float =0.0): #initial variable 
		#define our initial variables
		self.account_number = account_number
		self.owners_name = owners_name
		self.balance = balance	 
		self._password = password  #_password means for internal use/private

		#creating methods
	
		#authenticate with password
	def	authenticate(self):
		input_password = input ("Enter account password: ").strip()
			#check  for correct paswword
		if input_password == self._password:
			return True
			#otherwise
			print("incorrect password")	
			return false








	#method to deposit funds
	def deposit(self, amount: float):
		#check for positive number 
		if amount <=0:
			print("deposit amount must be positive")
			return
		self.balance += amount 		
		#print out the result
		print (f"deposited ${amount:.2f} succesfully.New balance is ${self.balance:.2f}")	

	#methods to withdraw funds		
	def withdraw(self, amount:float):
		#check for positive number
		if amount <=0:
			print("withdrawal amount must be positive")
			return #(otherwise)
		#check for sufficient funds
		if amount > self.balance:
			print ("insufficient fund.Withdrawal cancelled")
			return
			#remove amount from your balance
		self.balance -= amount
		print (f"withdrawal ${amount:.2f} successful!!. New balance is ${self.balance:.2f}")		

	#method to check balances
	def check_balance(self):
		#print out a nice little report of account number, owner and accont balance
		print(
			f"Account Number : {self.account_number}," 
			f"Owner: {self.owners_name},"
			f"Balance: $ {self.balance:.2f}"
			)

#create savings account
class SavingsAccount(BankAccount):
	#create initialization function
	def __init__(
		self,
		account_number: str,
		owners_name: str,
		password : str,
		balance: float = 0.0,
		interest_rate:float = 0.01,
		max_withdrawals_per_month: int = 3
		):

		#define our initial variables
		super().__init__(account_number, owners_name, password, balance)
		
		self.interest_rate = interest_rate
		self.max_withdrawals_per_month = max_withdrawals_per_month	
		self.withdrawals_this_month = 0

		#creating methods ( things that savings account need or entails)
	def apply_interest(self):
		#calculate interest
		interest_amount = self.balance * self.interest_rate
		#Add interest to balance
		self.balance += interest_amount

		#print our confirmation	
		print(
			f"interest of ${interest_amount: .2f} applied at the rate of %{self.interest_rate:.2f}"	
			f"New balance is ${self.balance:.2f}"
		)
		
		
	def withdraw(self, amount:float):
		#override parent withdraw to limit monthly withdrawal
		if self.withdrawals_this_month >= self.max_withdrawals_per_month:
			print(f" withdrawal limit reached! you can only withraw"
		 	  	f"{self.max_withdrawals_per_month} times per month."
			)	

			return
		#show the balance before attempting to withdraw
		prev_balance = self.balance
		super().withdraw(amount)
			 
		#check if the withdrawal was succesful by comparing balance
		if self.balance < prev_balance:
		 	#add a withdrawal instance 
		 	self.withdrawals_this_month +=1

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               
	def reset_withdrawals(self):
		#reset number of withdrawals at the begining of the new month
		self.withrawals_this_month = 0
		print("Monthly Withdrawal count reset to 0.")		


				
			# create main menu thing	
def main():
		#create a dictionary to store our accounts( bank accounts instnce)
		#Accounts = {}
		Accounts = load_accounts()

			#create our menu
		while True:
 		#clear the screen 
			#os.system("clear")
			print("***simple bank account simulator with savings ***") 
			print("1. create checking account")
			print("2. create savings account")
			print("3. Deposit")	
			print("4.Withdraw")
			print("5.check balance")
			print("6. Apply interest to savings")
			print("7. Reset Monthly Withdraw  count  for savings")
			print("8.Exit")

		#grab user selection
			choice = input("Enter your choice: ").strip()
				
		#choice logic   
			if choice == "1":
			
				#create checkin account account 
				acc_num = input("Enter new account number: ").strip()
				owner = input("Enter owners name: ").strip()
				password = input ("create a password for this account: ").strip()
				#logic for exiting account	
				if acc_num in Accounts:
					print("Error: An account with that number already exists")
					input("Press Enter to continue...")
					continue
	
				#Add new account (acc_num) to account list (otherwise)
				Accounts[acc_num] = BankAccount(account_number=acc_num, owners_name=owner, password= password)		
				print(f"Account {acc_num} created successfully.")
				
				#save the changes to a file
				save_accounts(Accounts)		
				
				print(Accounts) 
				input("Press Enter to continue...")
				continue 
			
			#create savings account
			elif choice == "2":
				acc_num = input("Enter new account number: ").strip()
				owner = input("Enter owners name: ").strip()
				password = input ("create a password for this account: ").strip()

				#logic for exiting account	
				if acc_num in Accounts:
					print("Error: An account with that number already exists")
					input("Press Enter to continue...")
					continue
				  #Allow user to set their interest rate
				try:
					rate = float(input("Enter interest rate (i.e 0.02 for 2%: ").strip())
				except ValueError:
					print("Invalid interest rate, Defaulting to 1%. ")
					rate = 0.01	  
				try:
					max_withdrawals = int (input("Enter max withdrawals per month: ").strip())
				except ValueError:
					print('Invalid Input.Defaulting to 3 withdrawals per month.')			
					max_withdrawals = 3

				#add everything to savings account class
				Accounts[acc_num] = SavingsAccount (
					account_number = acc_num,
					owners_name = owner,
					password = password,
					interest_rate = rate,
					max_withdrawals_per_month = max_withdrawals
				)	
			#output results
				print(f"savings account {acc_num} created successfully.")
				
				#save the changes to a file
				save_accounts(Accounts)				

				input("press Enter to continue")
				continue
			#Deposit
			elif choice == "3":
				acc_num = input("Enter account number: ").strip()
				#logic to seee if account exist
				if acc_num not in Accounts:
					print("Account not found !")
					input("Press Enter to continue...")
					continue

				# prompt for passsword
				if not Accounts[acc_num].authenticate():
					input("Press enter to continue....")
					continue

				#let add deposit with error handling	
				try:
					amount = float(input("Enter deposit amount: ").strip())
				except ValueError:
					print("Invalid amount.please try again.")
					input("Press Enter to continue...")
					continue
				#lets add amount to bank account
				Accounts[acc_num].deposit(amount)	

				#save the changes to a file
				save_accounts(Accounts)

				input("Press Enter to continue...")

				#withdrawal
			elif choice == "4":		
				acc_num = input("Enter account number: ").strip()
				#logic to see if account exist
				if acc_num not in Accounts:
					print("Account not found!")
					input("Press Enter to continue...")					
					continue

					# prompt for passsword
				if not Accounts[acc_num].authenticate():
					input("Press enter to continue....")
					continue

				# let add withdrawal with error handling
				try:
 					amount = float(input("Enter withdrawal amount: ").strip()) 
				except ValueError:
					print("Invalid amount. please try again.")
					
					input("Press Enter to continue...")
					continue

				#let withdraw
				Accounts[acc_num].withdraw(amount)
			
				#save the changes to a file
				save_accounts(Accounts)

				input("Press Enter to continue...")	

			#check balance
			elif choice == "5":
				#we need to know which acccount 
				acc_num = input("Enter account number: ").strip()
				#error handling to make sure number exist
				if acc_num not in Accounts:
					print("Account not found.") 
					input("Press Enter to continue...")
					continue
				
				# prompt for passsword
				if not Accounts[acc_num].authenticate():
					input("Press enter to continue....")
					continue

				#run check on bank balance
				Accounts[acc_num].check_balance()

 
			# apply interest to savings
			elif choice == "6":
				#check for account exist	
				acc_num = input("Enter savings account number: ").strip()
				if acc_num not in Accounts:
					print("Account not found.")
					input("press Enter to Continue....")
					continue

				# prompt for passsword
				if not Accounts[acc_num].authenticate():
			                                                                                                                                                                                                                                                                                                                                       		input("Press enter to continue....")
				continue

				#check and see if savings account instance exists
				if not isinstance(Accounts[acc_num], SavingsAccount):										
					print("This feature is only available for savingsaccount")
				else:
				#Apply the interest 
					Accounts[acc_num].apply_interest()
			
				#save the changes to a file
				save_accounts(Accounts)		

				input("Press enter to continue")
				continue
			
			#Reset Monthly Withdraw  count  for savings
			elif choice  == "7":
				acc_num = input("Enter savings account number: ").strip()
				if acc_num not in Accounts:
					print("Account not found!!")
					input ("Press Enter to continue..")
					continue
				#Ensure this is a savings account
				if not isinstance(Accounts[acc_num], SavingsAccount):
					print("This feature is only for savings accounts!!!")
				else:
					Accounts[acc_num].reset_withdrawals()
				
				#save the changes to a file
				save_accounts(Accounts)

				input("Press Enter to continue.....")
			
			#exit			
			elif choice == "8":
				print("exiting the bank program. Goodbye!")
				break
			else:
				print("invalid choice. please enter 1-8")
					
# start program
main()