import pandas as pd
from faker import Faker
import random

fake = Faker('en_IN')

# Departments and other options
departments = ['Computer Science', 'Electronics', 'Mechanical', 'Civil', 'Electrical']
designations = ['Professor', 'Associate Professor', 'Assistant Professor', 'Lecturer']
specializations = ['Machine Learning', 'Data Structures', 'Computer Networks', 'Database Systems', 
                   'Operating Systems', 'Web Development', 'Embedded Systems', 'Digital Electronics']

# Generate teacher data with ALL required fields
teachers = []
for i in range(50):
    teachers.append({
        'id': f'T{i+1:03d}',
        'name': fake.name(),
        'department': random.choice(departments),
        'designation': random.choice(designations),
        'specialization': random.choice(specializations),
        'email': fake.email(),
        'phone': fake.phone_number(),
        'office_hours': f'{random.randint(9,15)}:00 - {random.randint(16,18)}:00'
    })

# Generate student data with ALL required fields
students = []
years = ['1st Year', '2nd Year', '3rd Year', '4th Year']
for i in range(200):
    students.append({
        'roll_number': f'21{random.randint(1000,9999)}',
        'name': fake.name(),
        'department': random.choice(departments),
        'year': random.choice(years),
        'email': fake.email(),
        'phone': fake.phone_number(),
        'section': random.choice(['A', 'B', 'C'])
    })

# Save to CSV with your specific path
pd.DataFrame(teachers).to_csv(r'C:\Users\shafiiya shaik\Desktop\CLG_AI_bot\teachers.csv', index=False)
pd.DataFrame(students).to_csv(r'C:\Users\shafiiya shaik\Desktop\CLG_AI_bot\students.csv', index=False)

print("=" * 50)
print("✅ Synthetic data generated successfully!")
print("=" * 50)
print(f"📁 Location: C:\\Users\\shafiiya shaik\\Desktop\\CLG_AI_bot\\")
print(f"👨‍🏫 Teachers: {len(teachers)} records")
print(f"👨‍🎓 Students: {len(students)} records")
print("=" * 50)
print("\nColumns in teachers.csv:")
print(list(pd.DataFrame(teachers).columns))
print("\nColumns in students.csv:")
print(list(pd.DataFrame(students).columns))
print("=" * 50)
