def analyze_student_performance(student_grades):
    strengths = []
    weaknesses = []
    total_score = 0
    subject_count = 0
    
    for subject, score in student_grades.items():
        for subject, score in student_grades.items():
    if score < 0 or score > 100:
        continue 
        total_score += score
        subject_count += 1
        
        if score >= 85:
            strengths.append(subject)
        elif score < 60:
            weaknesses.append(subject)
    
    if subject_count > 0:
        average = total_score / subject_count
    else:
        average = 0
    
    if average >= 80:
        status = "Excellent"
    elif average >= 65:
        status = "Good"
    else:
        status = "Needs Improvement"
    
    return strengths, weaknesses, average, status

# Test
test_data = {"Math": 90, "Physics": 88, "Chemistry": 65, "Biology": 55}
result = analyze_student_performance(test_data)

print("Result:", result)
