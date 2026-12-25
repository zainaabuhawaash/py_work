total_seconds = int(input("Enter the number of seconds: "))

min = total_seconds // 60
sec = total_seconds % 60

print(f"Session length: {min} minutes and {sec} seconds.")

#905 = 15 minutes and 5 seconds
#60 = 1 minute and 0 seconds
#59 = 0 minutes and 59 seconds