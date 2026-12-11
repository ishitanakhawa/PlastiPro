
import pandas as pd
import random
from datetime import datetime, timedelta

# Make the dataset reproducible
random.seed(42)

# Synthetic complaint categories and sample descriptions
complaint_templates = {
    "Sealing Defect": [
        "Customer reported that bottles are leaking because the caps were not sealed properly.",
        "Several packages were found open due to weak sealing.",
        "The sealing machine appears to have left gaps in the package seal.",
        "Customer complained that liquid was leaking from improperly closed caps."
    ],

    "Labelling Defect": [
        "Customer received bottles with incorrectly printed labels.",
        "The product labels were placed upside down on several containers.",
        "Some packages had missing product information on their labels.",
        "The printed batch number was unclear and difficult to read."
    ],

    "Cracking Defect": [
        "Several plastic containers were found cracked during inspection.",
        "Customer reported cracks on the sides of delivered bottles.",
        "Some containers broke during normal handling.",
        "Cracks were observed near the bottom of plastic packaging."
    ],

    "Material Defect": [
        "The plastic material used in the packaging was unusually thin.",
        "Customer reported weak packaging material that bends easily.",
        "Some plastic containers appeared to have uneven thickness.",
        "The packaging material was brittle and broke easily."
    ],

    "Packaging Damage": [
        "Several packages arrived with damaged outer packaging.",
        "The packaging was crushed during transportation.",
        "Customer reported scratches and dents on delivered containers.",
        "Multiple packages were found damaged when received."
    ]
}

# Departments and locations
departments = [
    "Production",
    "Quality Control",
    "Packaging",
    "Warehouse",
    "Transportation"
]

locations = [
    "Vadodara Factory",
    "Packaging Unit",
    "Warehouse",
    "Dispatch Area",
    "Customer Delivery Location"
]

sources = [
    "Customer Feedback",
    "Quality Inspection",
    "Safety Incident Note",
    "Internal Complaint"
]

# Generate 120 synthetic complaints
complaints = []
ground_truth = []

start_date = datetime(2026, 10, 1)

for i in range(1, 121):

    # Select a random defect category
    cause = random.choice(list(complaint_templates.keys()))

    # Select a complaint description
    complaint_text = random.choice(complaint_templates[cause])

    # Generate a random date
    complaint_date = start_date + timedelta(days=random.randint(0, 44))

    # Generate a random department and location
    department = random.choice(departments)
    location = random.choice(locations)
    source = random.choice(sources)

    # Generate affected quantity
    quantity = random.randint(5, 100)

    # Add the complaint to the main dataset
    complaints.append({
        "complaint_id": f"PP{i:03d}",
        "date": complaint_date.strftime("%Y-%m-%d"),
        "source": source,
        "department": department,
        "location": location,
        "quantity_affected": quantity,
        "complaint_text": complaint_text
    })

    # Keep the expected cause separately for later evaluation
    ground_truth.append({
        "complaint_id": f"PP{i:03d}",
        "expected_cause": cause
    })


# Convert lists into DataFrames
complaints_df = pd.DataFrame(complaints)
ground_truth_df = pd.DataFrame(ground_truth)

# Save both datasets
complaints_df.to_csv("data/complaints.csv", index=False)
ground_truth_df.to_csv("data/ground_truth.csv", index=False)

print("Synthetic complaint dataset generated successfully!")
print("Total complaints:", len(complaints_df))
print("\nFirst 5 complaints:")
print(complaints_df.head())

print("\nComplaint dataset shape:", complaints_df.shape)
print("\nCause distribution:")
print(ground_truth_df["expected_cause"].value_counts())
