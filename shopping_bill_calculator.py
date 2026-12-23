notebook = 40
pen = 10
no_of_notebooks = int(input("Enter the number of notebooks: "))
no_of_pens = int(input("Enter the number of pens: "))
print(notebook)
print(pen)
total_cost_notebook = no_of_notebooks * notebook
total_cost_pen = no_of_pens * pen
total_shopping_bill = total_cost_notebook + total_cost_pen
print(total_shopping_bill)
average_bill = total_shopping_bill / (no_of_notebooks + no_of_pens)
print(average_bill)
