"""
i = 0

while i < 5:
 i = i + 1
 print(i)
"""
"""
i = 0

while i < 12:
    i = i +1
    print (f'5 * {i} = {i*5}' )
    """
   
""" 
i = 1
rows = 5
 
while i<rows:
    i = i + 1
    print(f'{'*'* i}') 
    """
    
rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    print("*" * i)
  