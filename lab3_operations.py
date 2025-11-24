#1er etape
print("=== OPÉRATIONS ARITHMÉTIQUES ===")
a = 15
b = 4

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")    
print(f"{a} // {b} = {a // b}")  
print(f"{a} % {b} = {a % b}")    
print(f"{a} ** {b} = {a ** b}")  
#2eme etape
print("\n=== COMPARAISONS ===")
x = 20
y = 15

print(x == y)   
print(x != y)  
print(x < y)    
print(x >= y)   

print("abc" < "abd")   
print(True > False) 
#3eme etape
print("\n=== LOGIQUE BOOLÉENNE ===")
age = 22
permis = True
casier_vierge = False

peut_conduire = (age >= 18) and permis
print(f"Peut conduire : {peut_conduire}")

peut_louer_voiture = (age >= 21) or (permis and casier_vierge)
print(f"Peut louer une voiture : {peut_louer_voiture}")

sanction = not casier_vierge
print(f"Sanction : {sanction}")  


