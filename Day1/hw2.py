# Program 1
import numpy as np

salary = np.array([20000, 25000, 30000, 35000, 40000])

increment = salary * 0.15

new_salary = salary + increment

print("Employee Salary Analytics")
print("---------------------------")
print("Old Salaries:", salary)
print("Salary Increment:", increment)
print("New Salaries:", new_salary) 

# Program 2
import numpy as np
sales = np.array([60000, 45000, 75000, 30000, 50000, 40000])
target = 50000
low_performers = np.where(sales < target)[0] + 1

achievers = np.where(sales >= target)[0] + 1

failed_count = np.sum(sales < target)

achieved_count = np.sum(sales >= target)
print("Business and Sales Analytics")
print("-----------------------------")
print("Employee Sales:", sales)
print("Monthly Target:", target)

print("Low Performing Employees:", low_performers)
print("Target Achieved Employees:", achievers)

print("Employees Failed:", failed_count)
print("Employees Achieved:", achieved_count)