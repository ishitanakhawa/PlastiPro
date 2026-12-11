
import pandas as pd

# Load the original complaint dataset
complaints = pd.read_csv("data/complaints.csv")

# Load expected causes for evaluation
ground_truth = pd.read_csv("data/ground_truth.csv")

# Combine the two datasets internally
combined = complaints.merge(
    ground_truth,
    on="complaint_id"
)

# Select 6 complaints from each cause category
test_data = combined.groupby(
    "expected_cause",
    group_keys=False
).sample(n=6, random_state=42)

# Shuffle the selected complaints
test_data = test_data.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

# Separate the test inputs from expected answers
test_cases = test_data.drop(
    columns=["expected_cause"]
)

answer_key = test_data[
    ["complaint_id", "expected_cause"]
]

# Save both files
test_cases.to_csv(
    "data/test_cases.csv",
    index=False
)

answer_key.to_csv(
    "evaluation/answer_key.csv",
    index=False
)

# Display results
print("TEST DATASET CREATED SUCCESSFULLY!")
print("Total test complaints:", len(test_cases))

print("\nExpected cause distribution:")
print(answer_key["expected_cause"].value_counts())

print("\nFirst 5 test complaints:")
print(test_cases.head())
