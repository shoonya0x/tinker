# tinkering with variable scopes in Python.
from rich.prompt import Prompt
import sys
import time
import itertools

def execute_option(response):
    if response == 1:
        fib(list_flag=False)
    elif response == 2:
        fib_list = fib(list_flag=True)
        print(f"Fibonacci series as a list: {fib_list}")
    elif response == 3:
        print_variable_scope()

def get_fib_input():
    cnt = 0
    n = int(Prompt.ask("[italic]Enter a number of your choice (less than 1000) to generate the Fibonacci series [/italic]"))
    while n <= 0 and cnt < 3:
        cnt += 1
        n = int(Prompt.ask("[italic]Please enter a positive integer [/italic]"))
    if n <= 0 and cnt >= 3:
        print("[italic]You have exceeded the maximum number of attempts. Please try again later.[/italic]")
    else:
        return n
    print("[italic]Thank you for using the Fibonacci series generator![/italic]")    

def fib(list_flag):  # return Fibonacci series up to n
    """ Return a list containing the Fibonacci series up to n."""
    n = get_fib_input()
    result = []
    a, b = 0, 1
    while a < n:
        if list_flag:
            result.append(a)    # see below
        else:
            print(a, end=' ')
        a, b = b, a+b
    if list_flag:
        return result
    else:
        print()  # for newline after printing the series        

def print_variable_scope():    
    """ Print the variable from all the scopts (local, global and built-in) of the current module"""
    l = 10
    print(f"[italic]Local Variables: {locals()}[/italic]")
    #print(f"[italic]Global Variables: {globals()}[/italic]")
    print(f"########## Begin Global Variables ########## ")  
    for name in globals():           
        print(f"  {name}: {globals()[name]}")
    print(f"########## End Global Variables ########## ")  
    for name in dir(__builtins__):
        print(f"  {name}: {getattr(__builtins__, name)}")


if __name__ == "__main__":
    response = int(Prompt.ask("""
                    [italic]What would you like to do?. Choose one of the numberic options below:
                    1: Print the Fibonacci series less than a given number
                    2: Return the Fibonacci series as a list
                    3: Print the variables from all the scopes (local, global and built-in) of the current module.[/italic]
                    """))
    
    execute_option(response)