exam_name = input("enter exam name:")
days = int(input("enter the number of days :"))
hours = int(input("enter no. of hours per day :"))

print("study plan for:",exam_name)
print("days:",days)
print("hours per day:", hours)

weak_subjects = (input("enter weak subjects(comma separated): ").split(","))
strong_subjects = (input("enter strong subjects(comma separated):").split(","))

print("weak subjects:",weak_subjects)
print("strong subjects:", strong_subjects)

print("\n daywise study plan:")

for day in range(1, days + 1):
    if day <= len(weak_subjects):
        topic = weak_subjects[day - 1]
    else:
        topic = strong_subjects[(day - 1) % len(strong_subjects)]
    print(f"day {day}: study {topic.strip()} for {hours} hours")

print("\n study tips:")
print(" revise what you studied the same day")
print("practice problems after theory")
print("take short breaks to avoid burn out");
print("sleep well before exams")

print("\n good luck and you got this")
