bill_amount = float(input("Bill Amount: "))
bank_card = input("Bank card: yes/no :")

flat_discount = 0
if bill_amount >= 1499 :
    flat_discount = 8
elif bill_amount >= 799 :
    flat_discount = 7
elif bill_amount >= 249:
    flat_discount = 4
flat_discount_amount = (flat_discount/100.0) * bill_amount

bank_discount = 0
if bank_card == 'yes':
        if bill_amount >=1999:
            bank_discount = 6
        elif bill_amount >= 999:
            bank_discount = 5
bank_discount_amount = (bank_discount/100.0) * bill_amount

free_shipping = False
if bill_amount >= 299 :
    free_shipping = True

paid_amount = bill_amount - flat_discount_amount - bank_discount


print(f"Bill Amount: {bill_amount}")
print(f"Flat Discount: {flat_discount}")
print(f"Flat Discount Amount: {flat_discount_amount}")
print(f"Bank Discount: {bank_discount}%")
print(f"Bank Discount: {bank_discount_amount}")
print(f"Total paid able amount: {paid_amount}")
if free_shipping :
     print("Free Shipping")
else:
     print("No Free shipping")
     print(f"shipping charge : 60")
     print (f"Total payable: paid amount + shipping :{paid_amount + 60}" )