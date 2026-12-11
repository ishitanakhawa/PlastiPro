
import pandas as pd
import matplotlib.pyplot as plt

# Load the complaint dataset
data = pd.read_csv("data/complaints.csv")

# Display first 5 records
print("FIRST 5 COMPLAINTS")
print(data.head())

# Check dataset dimensions
print("\nDATASET SHAPE")
print(data.shape)

# Check column information
print("\nDATASET INFORMATION")
data.info()

# Check missing values
print("\nMISSING VALUES")
print(data.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(data.duplicated().sum())

# Check unique complaint IDs
print("\nUNIQUE COMPLAINT IDs")
print(data["complaint_id"].nunique())

# Check complaint sources
print("\nCOMPLAINT SOURCES")
print(data["source"].value_counts())

# Check departments
print("\nDEPARTMENT DISTRIBUTION")
print(data["department"].value_counts())

# Visualise complaint sources
data["source"].value_counts().plot(
    kind="bar",
    title="Complaint Distribution by Source"
)

plt.xlabel("Complaint Source")
plt.ylabel("Number of Complaints")
plt.tight_layout()
plt.savefig("outputs/complaint_sources.png")
plt.show()
