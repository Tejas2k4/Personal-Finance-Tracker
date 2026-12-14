print('='*50)
print( '    PERSONAL FINANCE CALCULATOR')
print('='*50)

print('-'*50)
print('Income Details:-')
print('-'*50)
full_name=input('Enter your full name :')
monthly_salary=float(input('Enter your monthly salary :'))
annual_bonus=float(input('Enter your Annual bonus :'))
monthly_side_income=float(input('Enter your monthly side income :'))

print('-'*50)
print('Expense Details')
print('-'*50)
rent=float(input('Enter your monthly rent :'))
food=float(input('Enter your monthly food budget :'))
transport=float(input('Enter your monthly transport cost :'))
utilities=float(input('Enter your monthly utility cost :'))
entertainment=float(input('Enter your monthly entertainment cost :'))

print('-'*50)
print('Saving Goal')
print('-'*50)
current_saving=float(input('Enter your current savings :'))
target_saving=float(input('Enter your Target saving :'))
timeline=float(input('Enter your desired timeline to reach the goal in months :'))

print('-'*50)
print( 'Processing')
print('-'*50)


print('-'*50)
print((full_name),"'s Personal Financial Breakdown" )
print('-'*50)


monthly_bonus=(annual_bonus)/12

total_monthly_income=(monthly_salary)+(monthly_bonus)+(monthly_side_income)

total_monthly_expenses=rent+food+transport+utilities+entertainment

monthly_saving=total_monthly_income-total_monthly_expenses

annual_income=monthly_salary*12

annual_expenses=total_monthly_expenses*12

annual_saving=monthly_saving*12

rent_percentage=(rent/total_monthly_expenses) * 100
food_percentage=(food/total_monthly_expenses) * 100

saving_percentage=(monthly_saving/total_monthly_income) * 100

expense_ratio=(total_monthly_expenses/total_monthly_income) * 100

saving_gap=target_saving-current_saving

required_monthly_saving=saving_gap/timeline

estimated_months_reach_goal = saving_gap / monthly_saving

weekly_income=total_monthly_income/4

weekly_expenses=total_monthly_expenses/4

daily_income=total_monthly_income/30

daily_expenses=total_monthly_expenses/30

print('-'*50)
print('Income Bonus')
print('-'*50)

print('Salary : ',(monthly_salary))
print('Monthly Bonus : ',(monthly_bonus))
print('Side Income :',(monthly_side_income))
print('Total Income :',(total_monthly_income))

print('-'*50)
print('Expense Breakdrown')
print('-'*50)

print('Rent : ',(rent))
print('Food : ',(food))
print('Transport : ',(transport))
print('Utilities : ',(utilities))
print('Entertainment : ',(entertainment))
print('Total Expenses : ',(total_monthly_expenses))

print('-'*50)
print('Savings & Analysis')
print('-'*50)

print('Monthly Savings : ',(monthly_saving))
print('Saving Rate : ',(saving_percentage))
print('Expense Ratio : ',(expense_ratio))
print('Annual Savings potential : ',(annual_saving))

print('-'*50)
print('Saving Goal Planning')
print('-'*50)


print('Current Saving : ',(current_saving))
print('Target Savings : ',(target_saving))
print('Savings Gap : ',(saving_gap))
print('Desired Time : ',(timeline))
print('Needed Monthly saving : ',(required_monthly_saving))
print('Estimated time to reach goal : ',(estimated_months_reach_goal))


print('-'*50)
print('Weekly & Daily view')
print('-'*50)

print('Weekly Income : ',(weekly_income))
print('Weekly Expenses : ',(weekly_expenses))
print('Daily Income : ',(daily_income))
print('Daily Expenses : ',(daily_expenses))

print('-'*50)
print('Annual Overview')
print('-'*50)


print('Annual Income : ',(annual_income))
print('Annual Expenses : ',(annual_expenses))
print('Estimated Annual Savings  : ',(annual_saving))
























