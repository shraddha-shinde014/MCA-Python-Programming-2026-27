def student_result(name, *marks, **details):

    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)

    print("Student Name:", name)
    print("Roll Number:", details["roll_no"])
    print("Class:", details["class"])

    print("Total Marks:", total)
    print("Average Marks:", average)
    print("Highest Marks:", highest)


student_result(
    "Rahul",
    80, 75, 90, 85,
    roll_no=101,
    **{"class": "MCA"}
)