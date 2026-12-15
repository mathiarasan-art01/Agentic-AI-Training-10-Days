import numpy as np
marks = np.array([ 60, 95, 25, 88, 70,85, 45, 90, 35, 78])

tot = np.sum(marks)

average = np.mean(marks)

high_marks = np.max(marks)
low_marks = np.min(marks)

passguys = np.sum(marks >= 40)

failguys = np.sum(marks < 40)

top_students = np.where(marks >= 85)[0] + 1

sorted_marks = np.sort(marks)
rev =np.flip(sorted_marks)
top_3 = rev[:3]

print("Total Marks:", tot)
print("Average Marks:", average)
print("Highest Marks:", high_marks)
print("Lowest Marks:", low_marks)
print("Students Passed:", passguys)
print("Students Failed:", failguys )
print("Top Performing Students:", top_students)
print("Top 3 Marks:", top_3)