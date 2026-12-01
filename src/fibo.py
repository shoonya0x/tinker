# Fibonacci with a function
from rich import print
from rich.prompt import Prompt

def fib(n): #Write Fibonacci Series less than n
    """ Print a Fibonacci series less than n"""
    a, b = 0, 1
    if n <= 0:
        print("Please enter a postive integer")
    else:
        while a < n:
            print(a, end = ' ')
            a, b = b, a + b
        print()


# Function call
cnt = 0
n = int(Prompt.ask("[italic]Enter a number of your choice (less than 1000) to generate the Fibonacci series [/italic]"))
while n <= 0 and cnt < 3:
    cnt += 1
    n = int(Prompt.ask("[italic]Please enter a positive integer [/italic]"))
if n <= 0 and cnt >= 3:
    print("[italic]You have exceeded the maximum number of attempts. Please try again later.[/italic]")
else:
    fib(n)
print("[italic]Thank you for using the Fibonacci series generator![/italic]")    
