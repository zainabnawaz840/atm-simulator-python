psw="123456"
bal=23000
user=None
count=0
for i in range(3,0,-1):
  pin=input("Enter Your Pin")
  count+=1
  if (pin!=psw):
    if(i==1):
       print("Wrong Password!")
       break
    print(f"Wrong Password!\nYou have {i-1} more attempts!")


   
  else:
      break
if count<3:
  while(user!=0):
      user=int(input("What do you want to do\n1.Blance Check account balance\n2.Withdraw Money\n3.Deposit Money\n)0.Exit"))
      if user==1:
          print(f"Your current balance is {bal} ")
      elif user==2:
          mon=int(input("enter the amount you want to withdraw "))
          if mon>bal:
              print("Not sufficient balance for the transaction")
          else:
              bal-=mon
              print("Transaction Completed")
              
      elif user==3:
          mon=int(input("Enter the amount you want to deposit"))
          bal+=mon
    
        




