import math
def Prime_Number_check():
  num=int(input())
  if (num<=1):
    print("Not a prime number:",num)
    return
  isPrime=True
  for i in range(2,int(math.sqrt(num))+1):
    if (num % i == 0):
      isPrime = False
      break
  if (isPrime ==True):
    print("Prime Number:",num)
  else:
    print("Not a prime number:",num)
Prime_Number_check()
Prime_Number_check()
Prime_Number_check()
Prime_Number_check()
Prime_Number_check()



def student_id(name,rollNo,batch="2027",program="B.Tech"):
  print("Name:",name)
  print("Roll Number:",rollNo)
  print("Batch:",batch)
  print("-------------------------------")
#Positional arguments
print("Positional argumets")
student_id("Teja","R0127","B.Tech","2025-29")
student_id("R0127","Teja","B.Tech","2025-29")

#Keyword Arguments
print("Keyword Argruments")
student_id(batch ="2026-30",name="Sai",program="B.Tech",rollNo="04201")

#Default Arguments
print("Default Arguments")
student_id("Teja","R0127","B.Tech","2025-29")
student_id("Manoj","R02")

#without variable length Arguments
def add_two_numbers(num1,num2):
  return num1 + num2
def add_three_numbers(num1,num2,num3):
  return num1 + num2 + num3
print(add_three_numbers(10,20,300))
print(add_two_numbers(10,20))