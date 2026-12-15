import pandas as pd

df = pd.read_csv('student_dataset_30.csv')

print(df.head(10))
print(df.tail(10))


print(df.shape)

print(df[df.isna().any(axis=1)])


print (df[df["Attendance (%)"]<70])

top_per_dept = (
    df.sort_values("Internal Exam Mark (100)", ascending=False)
      .drop_duplicates(subset=["Department"], keep="first")
)


print (top_per_dept)

average = ( df.groupby('Department')['Internal Exam Mark (100)'].mean() )
print(average)


cor = df["Internal Exam Mark (100)"].corr(df['Study Hours (per day)'])
print (cor)

high_att = (df[(df["Attendance (%)"]>=85 )& (df["Internal Exam Mark (100)"]<60 
                                                                     )])
print(high_att)

backlog_students = df[df['Backlogs'] > 2]

print(backlog_students[['Name', 'Department', 'Backlogs']])

print("placement_percentage: ")

placement_percentage = (
    df.groupby('Department')['Placement Status']
      .apply(lambda x: (x == 'Placed').sum() / len(x) * 100)
      .round(2)
)

print(placement_percentage)

