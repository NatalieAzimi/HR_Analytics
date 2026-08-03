#Questions I would like to explore:
#1. What is the average salary of employees in each department?
#2. Which department has the highest turnover?
#3. What are the most common reasons for termination?
#4. Is there a relationship between performance score and salary?
#5. Which department has the highest-paid employees?

import pandas as pd
df = pd.read_csv("HRDs.csv")
print(df.head())