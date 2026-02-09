salary = float(input())

increment_per = 0

if salary > 2000 :
    increment_per = 4
elif salary > 1200 :
    increment_per = 7
elif salary > 800 :
    increment_per = 10
elif salary > 400 :
    increment_per = 12
elif salary > 0 :
    increment_per = 15

increment = (increment_per/100.0) * salary
increment_salary = salary + increment

"""
	
Novo salario: 460.00
Reajuste ganho: 60.00
Em percentual: 15 %
"""
print(f"Novo salario: {increment_salary:.2f}")
print(f"Reajuste ganho: {increment:.2f}")
print(f"Em percentual: {increment_per} %")