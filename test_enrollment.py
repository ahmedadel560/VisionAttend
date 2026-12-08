from enrollment.student_enrollment import add_student, get_student

# إضافة طالب تجريبي
add_student("TEST001", "Ahmed Test", "test@example.com")

# البحث عن الطالب بعد إضافته
student = get_student("TEST001")

print("\nStudent Information:")
print(student)
