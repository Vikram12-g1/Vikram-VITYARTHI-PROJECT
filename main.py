import math
import random

# check if a number is prime
def checkifprime(n):
    if n <= 1:
        return False
    
    limit = int(math.sqrt(n)) + 1
    for i in range(2, limit):
        if n % i == 0:
            return False
    return True

# generating fibonacci series
def get_fib_sequence(n):
    seq = [0, 1]
    for i in range(2, n):
        # adding the last two numbers
        next_num = seq[i-1] + seq[i-2]
        seq.append(next_num)
    return seq

# function to remove duplicates from a list
def clean_duplicates(mylist):
    new_list = []
    for x in mylist:
        if x not in new_list:
            new_list.append(x)
    return new_list

# bubble sort algorithm to rank jobs
def sort_jobs(job_list):
    l = len(job_list)
    for i in range(l):
        for j in range(0, l-i-1):
            # check if current score is less than next score
            if job_list[j][1] < job_list[j+1][1]:
                # swap them using a temp variable
                temp = job_list[j]
                job_list[j] = job_list[j+1]
                job_list[j+1] = temp
    return job_list

print("   CAREER COUNSELLING APP v1.0   ")
name = input("Enter your name: ")

#fibonacci series
fib_nums = get_fib_sequence(15)
session_id = random.choice(fib_nums)
print("Welcome", name)
print("Your Session ID is:", session_id)

# dictionary
jobs = {
    "Web Developer": 0,
    "Data Analyst": 0,
    "Graphic Designer": 0,
    "Doctor": 0,
    "Civil Engineer": 0,
    "Bank Manager": 0
}

# taking input from user
print("\nEnter your skills (separated by comma):")
print("Examples: coding, math, drawing, biology, building, money")
user_input = input(">> ")

# split string into a list
raw_skills = user_input.split(",")

# removing spaces
skills = []
for s in raw_skills:
    skills.append(s.strip().lower())

# remove duplicates if user typed same thing twice
final_skills = clean_duplicates(skills)

# logic to give points based on skills
for skill in final_skills:
    if skill == "coding" or skill == "python":
        jobs["Web Developer"] = jobs["Web Developer"] + 20
        jobs["Data Analyst"] = jobs["Data Analyst"] + 10
        
    if skill == "math" or skill == "statistics":
        jobs["Data Analyst"] = jobs["Data Analyst"] + 25
        jobs["Bank Manager"] = jobs["Bank Manager"] + 15
        jobs["Web Developer"] = jobs["Web Developer"] + 5
        
    if skill == "drawing" or skill == "art":
        jobs["Graphic Designer"] = jobs["Graphic Designer"] + 30
        jobs["Web Developer"] = jobs["Web Developer"] + 5
        
    if skill == "biology" or skill == "science":
        jobs["Doctor"] = jobs["Doctor"] + 40
        
    if skill == "building" or skill == "physics":
        jobs["Civil Engineer"] = jobs["Civil Engineer"] + 35
        
    if skill == "money" or skill == "accounts":
        jobs["Bank Manager"] = jobs["Bank Manager"] + 30
        jobs["Data Analyst"] = jobs["Data Analyst"] + 10

# asking a logic question
print("\n[Logic Test] Answer this to get bonus points:")
rand_num = random.randint(10, 50)
print("Is", rand_num, "a Prime Number? (yes/no)")
ans = input(">> ").lower()

# checking if user answer is correct
is_correct_prime = check_prime(rand_num)

if (ans == "yes" and is_correct_prime == True) or (ans == "no" and is_correct_prime == False):
    print("Correct answer! +10 points to technical roles.")
    jobs["Data Analyst"] = jobs["Data Analyst"] + 10
    jobs["Web Developer"] = jobs["Web Developer"] + 10
    jobs["Civil Engineer"] = jobs["Civil Engineer"] + 10
else:
    print("Wrong answer. The number was", rand_num)

# convert dict to list so we can sort it
job_items = list(jobs.items())

# sort the jobs
sorted_jobs = sort_jobs(job_items)

# display results
print("\n--- Final Results ---")
for j in sorted_jobs:
    # j[0] is job name, j[1] is score
    if j[1] > 0:

        print(j[0], ":", j[1], "points")
