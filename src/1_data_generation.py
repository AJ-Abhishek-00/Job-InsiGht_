import pandas as pd
import numpy as np

np.random.seed(42)

roles = [
    'Data Analyst', 'Business Analyst', 'Data Scientist',
    'Power BI Developer', 'SQL Analyst'
]

cities = ['Bangalore', 'Hyderabad', 'Pune', 'Chennai', 'Delhi']
skills = ['Python', 'SQL', 'Power BI', 'Excel', 'Tableau', 'Statistics']
companies = ['TCS', 'Infosys', 'Wipro', 'Accenture', 'Deloitte']
experience_levels = ['Fresher', '1-3 Years', '3-5 Years']

data = []

for i in range(500):
    role = np.random.choice(roles)
    city = np.random.choice(cities)
    exp = np.random.choice(experience_levels)
    skill_set = ', '.join(np.random.choice(skills, size=np.random.randint(2,5), replace=False))
    
    salary = np.random.randint(4, 8) if exp == 'Fresher' else \
             np.random.randint(6, 12) if exp == '1-3 Years' else \
             np.random.randint(10, 18)

    data.append([
        role, city, exp, skill_set,
        salary * 100000,
        np.random.choice(companies)
    ])

df = pd.DataFrame(data, columns=[
    'Job_Role', 'City', 'Experience_Level',
    'Skills', 'Salary', 'Company'
])

df.to_csv('data/job_postings.csv', index=False)

print("✅ Job market dataset generated")
