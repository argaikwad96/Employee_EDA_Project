def average_salary(df):
    print("\nAverage Salary")
    print(df["Salary"].mean())


def highest_salary(df):
    print("\nHighest Salary")
    print(df["Salary"].max())


def lowest_salary(df):
    print("\nLowest Salary")
    print(df["Salary"].min())


def department_salary(df):
    print("\nAverage Salary by Department")
    print(df.groupby("Department")["Salary"].mean())


def city_salary(df):
    print("\nAverage Salary by City")
    print(df.groupby("City")["Salary"].mean())


def gender_salary(df):
    print("\nAverage Salary by Gender")
    print(df.groupby("Gender")["Salary"].mean())


def education_salary(df):
    print("\nAverage Salary by Education")
    print(df.groupby("Education")["Salary"].mean())


def performance_count(df):
    print("\nPerformance Ratings")
    print(df["Performance"].value_counts())


def work_mode_count(df):
    print("\nWork Mode Count")
    print(df["Work_Mode"].value_counts())


def top_5_salary(df):
    print("\nTop 5 Highest Paid Employees")
    print(df.nlargest(5, "Salary"))


def bottom_5_salary(df):
    print("\nBottom 5 Lowest Paid Employees")
    print(df.nsmallest(5, "Salary"))