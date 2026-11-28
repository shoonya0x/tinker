import sys
import time
import itertools
from tqdm import tqdm
from rich.progress import track

# tinker with for statement
words = ["Praveen", "Raghavendra", "Chaturvedi"]
for w in words:
    print(w, len(w))

emp_hist = {"Span Infotech": "Past", "ANZ": "Past", "Barclays": "Past", "ANZ": "Current"}

curr_employer = {"default_employer": "Current"}
for employer, status in emp_hist.items():
    if status == "Current":
        curr_employer[employer] = status

print(curr_employer)
print(len(curr_employer))

vResponse = input("\nDo you want to explore range() function?: (y/n)....")
if(vResponse == "y"):
    x = int(input("Enter a number <= 10: "))
    if x <= 10:
        print("Entering the range iteration.....")
        for i in range(x):
            print(i)
    else:
        print("End of range() Program....\n") 
else:
    print("End of range() Program....\n") 

vResponse = input("\nWant to try range via Spinner?: (y/n).... ")
if(vResponse == "y"):
    spinner_fwd = itertools.cycle(['|', '/', '-', '\\'])
    spinner_backwards = itertools.cycle(['\\', '-', '/', '|'])
    for n in range(5):
        for i in range(20):
            ticker = "." * n
            if(n % 2 == 0):
                spinner = next(spinner_fwd)
            else:
                spinner = next(spinner_backwards)
            sys.stdout.write(f"\r{ticker}{spinner}")
            sys.stdout.flush()
            time.sleep(0.1)
        sys.stdout.write("\b \b")
        print(f"{n}") 

    sys.stdout.write("\rWorking done...\n")
    burn = "\N{SUN BEHIND CLOUD}"      
    print(f"{burn * 5}")
else:
    print("End of Spinner Program.....\n")

vResponse = input("\nWant to try Progress Bar?: (y/n).... ")
if(vResponse == "y"):
    total = 20
    for i in range(total + 1):
        bar = "#" * i + "-" * (total - i)
        sys.stdout.write(f"\r[{bar}] {i * 100 // total}%")
        sys.stdout.flush()
        time.sleep(0.1)
    print("\n")
else:
    print("End of Progress Bar Program.....\n") 

vResponse = input("Want to test process progression via tqdm library?: (y/n).... ")
if(vResponse == "y"):
    for i in tqdm(range(50), desc="Processing"):
        time.sleep(0.05)
    print("\n")
else:
    print("End of tqdm progression program.....\n") 

vResponse = input("Want to test process progression via track library?: (y/n).... ")
if(vResponse == "y"):
    for i in track(range(50), description="Processing....."):
        time.sleep(0.05)
    print("\n")
else:
    print("End of track progression program.....\n") 

