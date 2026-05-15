import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

RAW_PATH = "data/raw/Healthcare-Diabetes.csv"

def main():
    df = pd.read_csv(RAW_PATH)

    print("Original shape:", df.shape)

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower()

    # Remove id column
    if "id" in df.columns:
        df = df.drop(columns=["id"])

    # Remove duplicates
    duplicates = df.duplicated().sum()
    print("Duplicate rows:", duplicates)
    df = df.drop_duplicates()

    # Validate medical ranges
    print("\nChecking unrealistic medical values...")
    print("Glucose < 40:", (df["glucose"] < 40).sum())
    print("BloodPressure < 40:", (df["bloodpressure"] < 40).sum())
    print("BMI < 15:", (df["bmi"] < 15).sum())
    print("Age < 0:", (df["age"] < 0).sum())

    # Create derived features
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 30, 50, 70, 100],
        labels=["Young", "Middle-Aged", "Senior", "Elderly"]
    )

    df["bmi_category"] = pd.cut(
        df["bmi"],
        bins=[0, 18.5, 25, 30, 100],
        labels=["Underweight", "Normal", "Overweight", "Obese"]
    )

    #Outcome distribution
    plt.figure()
    sns.countplot(x="outcome", data=df)
    plt.title("Diabetes Outcome Distribution")
    plt.savefig("data/raw/outcome_distribution.png")
    plt.close()

    #Glucose by outcomes
    plt.figure()
    sns.boxplot(x="outcome", y="glucose", data=df)
    plt.title("Glucose Levels by Outcome")
    plt.savefig("data/raw/glucose_by_outcome.png")
    plt.close()

    #Diabetes rate by BMI category
    plt.figure()
    bmi_rate = df.groupby("bmi_category", observed=True)["outcome"].mean().reset_index()
    sns.barplot(x="bmi_category", y="outcome", data=bmi_rate)
    plt.title("Diabetes Rate by BMI Category")
    plt.ylabel("Diabetes Rate (mean outcome)")
    plt.xticks(rotation=15)
    plt.savefig("data/raw/diabetes_rate_by_bmi.png")
    plt.close()

    print("Visualizations saved to data/raw/")

    # Save cleaned dataset
    df.to_csv("data/raw/cleaned_healthcare_diabetes.csv", index=False)

    print("\nCleaned dataset saved.")

if __name__ == "__main__":
    main()

