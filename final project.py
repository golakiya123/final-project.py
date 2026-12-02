import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = None

def load_data():
    global df
    file = input("Enter CSV file path: ")

    try:
        df = pd.read_csv(file)
        print("\nDataset loaded successfully!")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))
    except:
        print("Error loading dataset! Check file path.")

def explore_data():
    if df is None:
        print("Please load dataset first!")
        return

    while True:
        print("\n===== Explore Data =====")
        print("1. Display First 5 Records")
        print("2. Display Last 5 Records")
        print("3. Dataset Information")
        print("4. Column Names")
        print("5. Shape of Dataset")
        print("6. Back to Main Menu")

        ch = input("Enter your choice: ")

        if ch == '1':
            print(df.head())

        elif ch == '2':
            print(df.tail())

        elif ch == '3':
            df.info()

        elif ch == '4':
            print(df.columns.tolist())

        elif ch == '5':
            print("Dataset Shape:", df.shape)

        elif ch == '6':
            break

        else:
            print("Invalid Choice!")

def clean_data():
    global df

    if df is None:
        print("Please load dataset first!")
        return

    print("\nMissing Values Before Cleaning:")
    print(df.isnull().sum())

    if 'Age' in df.columns:
        df['Age'] = df['Age'].fillna(df['Age'].median())

    if 'Embarked' in df.columns:
        df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

    if 'Fare' in df.columns:
        df['Fare'] = df['Fare'].fillna(df['Fare'].median())

    if 'Cabin' in df.columns:
        df.drop(columns=['Cabin'], inplace=True)

    df.drop_duplicates(inplace=True)

    print("\nData Cleaning Completed!")
    print("\nMissing Values After Cleaning:")
    print(df.isnull().sum())

def dataframe_operations():
    if df is None:
        print("Please load dataset first!")
        return

    while True:
        print("\n===== DataFrame Operations =====")
        print("1. Select Column")
        print("2. Filter Survived Passengers")
        print("3. Filter Not Survived Passengers")
        print("4. Sort Data by Age")
        print("5. Back to Main Menu")

        ch = input("Enter your choice: ")

        if ch == '1':
            col = input("Enter column name: ")

            if col in df.columns:
                print(df[col])
            else:
                print("Column not found!")

        elif ch == '2':
            print(df[df['Survived'] == 1])

        elif ch == '3':
            print(df[df['Survived'] == 0])

        elif ch == '4':
            print(df.sort_values(by='Age'))

        elif ch == '5':
            break

        else:
            print("Invalid Choice!")

def statistics():
    if df is None:
        print("Please load dataset first!")
        return

    print("\n===== Descriptive Statistics =====")
    print(df.describe())

    print("\nTotal Passengers:", len(df))
    print("Survived Passengers:", (df['Survived'] == 1).sum())
    print("Not Survived Passengers:", (df['Survived'] == 0).sum())

    survival_rate = df['Survived'].mean() * 100
    print("Overall Survival Rate:", round(survival_rate, 2), "%")

    print("\nSurvival by Gender:")
    print(df.groupby('Sex')['Survived'].mean() * 100)

    print("\nSurvival by Passenger Class:")
    print(df.groupby('Pclass')['Survived'].mean() * 100)

def visualization():
    if df is None:
        print("Please load dataset first!")
        return

    while True:
        print("\n===== Titanic Data Visualization =====")
        print("1. Survival Count Plot")
        print("2. Survival by Gender")
        print("3. Survival by Passenger Class")
        print("4. Age Distribution")
        print("5. Age vs Survival")
        print("6. Survival by Embarked Port")
        print("7. Back to Main Menu")

        ch = input("Enter your choice: ")

        if ch == '7':
            break

        plt.figure(figsize=(8, 5))

        if ch == '1':
            sns.countplot(data=df, x='Survived')
            plt.title("Titanic Survival Count")
            plt.xticks([0, 1], ['Not Survived', 'Survived'])

        elif ch == '2':
            sns.countplot(data=df, x='Sex', hue='Survived')
            plt.title("Survival by Gender")

        elif ch == '3':
            sns.countplot(data=df, x='Pclass', hue='Survived')
            plt.title("Survival by Passenger Class")

        elif ch == '4':
            sns.histplot(data=df, x='Age', bins=20, kde=True)
            plt.title("Age Distribution of Passengers")

        elif ch == '5':
            sns.boxplot(data=df, x='Survived', y='Age')
            plt.title("Age vs Survival")

        elif ch == '6':
            sns.countplot(data=df, x='Embarked', hue='Survived')
            plt.title("Survival by Embarked Port")

        else:
            plt.close()
            print("Invalid Choice!")
            continue

        plt.xlabel("Passenger Data")
        plt.ylabel("Number of Passengers")
        plt.tight_layout()
        plt.show()

def save_data():
    if df is None:
        print("Please load dataset first!")
        return

    file = input("Enter output CSV file name: ")

    try:
        df.to_csv(file, index=False)
        print("Cleaned Dataset Saved Successfully!")
    except:
        print("Error saving dataset!")


print("\n===== TITANIC SURVIVAL ANALYSIS =====")
print("1. Load Dataset")
print("2. Explore Data")
print("3. Data Cleaning")
print("4. DataFrame Operations")
print("5. Descriptive Statistics")
print("6. Data Visualization")
print("7. Save Cleaned Dataset")
print("8. Exit")

while True:

    choice = input("\nEnter your choice: ")

    if choice == '1':
        load_data()

    elif choice == '2':
        explore_data()

    elif choice == '3':
        clean_data()

    elif choice == '4':
        dataframe_operations()

    elif choice == '5':
        statistics()

    elif choice == '6':
        visualization()

    elif choice == '7':
        save_data()

    elif choice == '8':
        print("Thank You for Using Titanic Survival Analysis!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
