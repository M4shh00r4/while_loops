n = int (input("Enter the number:"))

sum_while = 0
i = 1
while(i <= n):
    sum_while += i
    i += 1

print (f"Sum (using while loop) of the first {n} natural numbers = {sum_while}")    