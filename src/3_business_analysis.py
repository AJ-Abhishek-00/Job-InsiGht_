import pandas as pd

df = pd.read_csv('data/job_postings.csv')

print("="*60)
print("📊 JOB MARKET INSIGHTS")
print("="*60)

# Top roles
print("\n🔥 Most In-Demand Roles")
print(df['Job_Role'].value_counts())

# Skill frequency
print("\n🛠 Most Required Skills")
skills = df['Skills'].str.split(', ')
skill_counts = skills.explode().value_counts()
print(skill_counts)

# Salary by experience
print("\n💰 Salary by Experience Level")
print(df.groupby('Experience_Level')['Salary'].mean())

# City-wise demand
print("\n🏙 City-wise Job Demand")
print(df['City'].value_counts())

print("\n✅ Business analysis completed")
