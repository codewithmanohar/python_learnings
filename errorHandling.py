# try: 
#     x = int(input("Enter number : "))
#     print(10/x)

# except: 
#     print("Error occurred")

# ## if x = 0 then program get crash print error occurred 

try: 
    x = int(input("Enter a number : "))
    print(10/x)

except: 
    print("Error")

else: 
    print("No error")

finally: 
    print("Program done !")