import pandas as pd
skills_db=pd.read_csv('skills.csv')
skills_db["Skill"]=skills_db["Skill"].str.strip()
listofskills=skills_db.values.tolist()
print(listofskills)