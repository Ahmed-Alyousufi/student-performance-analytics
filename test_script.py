from student_analysis import analyze_student_performance

print("Test Results:")
test_data = {"Math": 90, "Physics": 88, "Chemistry": 65, "Biology": 55}
result = analyze_student_performance(test_data)

print("Strengths:", result[0])
print("Weaknesses:", result[1])
print("Average:", result[2])
print("Status:", result[3])