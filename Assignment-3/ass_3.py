customers = ["Ahmed", "Sara", "Omar", "Mona","Ali", "Nour", "Youssef", "Hana","Khaled", "Mariam", "Hassan", "Laila"] 
scores = [91, 45, 78, 66, 88, 30,72, 95, 51, 60, 84, 39]

risk_levels=[]

for name , score in zip(customers,scores) :
    if score >= 85:
         risk_levels.append('high')
    elif score >= 60:
             risk_levels.append('medium')
    else :
             risk_levels.append('low')
print('risk_levels : ',risk_levels)

s_high=0
s_meduim=0
s_low=0
total=0
for score, risk in zip(scores, risk_levels):
    total += score    
    if risk=='high' :
       s_high+=1
    elif risk=='meduim' :
        s_meduim+=1   
    elif risk=='low' :
         s_low+=1
         
average=total/len(customers)
print('The number of high Risk customers : ',s_high)
print('The number of mediume Risk customers : ',s_meduim)
print('The number of low Risk customers : ',s_low)
print('The number of average Risk customers : ',average)

lowest_s=scores[0]
higest_s=scores[0]
for i, name in zip(scores,customers) :
     if lowest_s> i :
       lowest_s=i
       best_customer = name
     if higest_s<i :
        higest_s=i
        worst_customer = name
print('The customer with the lowest risk score : ',lowest_s )
print('The customer with the higest risk score : ',higest_s )

print('========== CUSTOMER RISK REPORT ==========')

print("\nName          Score        Risk")
print("------------------------------------------")
for name, score, risk in zip(customers, scores, risk_levels):
     print(f"{name}\t\t{score}\t\t{risk}")

print('\t=============== SUMMARY ================')
print(f"High Risk : {s_high}")
print(f"Medium Risk : {s_meduim}")
print(f"Low Risk : {s_low}")
print(f"Average Score: {average:.2f}")
print(f'Best Customer :   {best_customer} {lowest_s}')
print(f'worst Customer :  {worst_customer} {higest_s}')

while True :
  print('\t========== MENU ==========')
  print(' 1. Show All Customers\n2. Search for a Customer\n0. Exit')
  print('==========================')
  choice=input('enter your choice : ')
  if choice == "1" :
      print('========== CUSTOMER RISK REPORT ==========')

      print("\nName          Score        Risk")
      print("------------------------------------------")
      for name, score, risk in zip(customers, scores, risk_levels):
          print(f"{name}\t\t{score}\t\t{risk}")

      print('\t=============== SUMMARY ================')
      print(f"High Risk : {s_high}")
      print(f"Medium Risk : {s_meduim}")
      print(f"Low Risk : {s_low}")
      print(f"Average Score: {average:.2f}")
      print(f'Best Customer :   {best_customer} {lowest_s}')
      print(f'worst Customer :  {worst_customer} {higest_s}')
  elif choice == '2':
        found = False
        name_s = input("Enter customer name: ")
        for name, score, risk in zip(customers, scores, risk_levels):
            if name_s == name.lower():
                print(f"\nName: {name}\n Score: {score}\n Risk: {risk}")
                found = True
                break
        if found == False:
            print('Customer not found!')
  elif choice == "0":
        print("Goodbye!")
        break
  else:
        print("Invalid choice! ")


