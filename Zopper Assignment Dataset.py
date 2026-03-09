import pandas as pd
import numpy as np

# -----------------------------
# PART 1 : POLICY SALES DATA
# -----------------------------

num_customers = 1000000

# Customer and Vehicle IDs
customer_id = np.arange(1, num_customers + 1)
vehicle_id = ["V" + str(i).zfill(7) for i in range(1, num_customers + 1)]

vehicle_value = 100000

# Tenure distribution (20%,30%,40%,10%)
tenure = np.random.choice(
    [1,2,3,4],
    size=num_customers,
    p=[0.2,0.3,0.4,0.1]
)

premium = tenure * 100

# Evenly distributed purchase dates across 2024
purchase_dates = pd.date_range(
    start="2024-01-01",
    end="2024-12-31",
    periods=num_customers
)

# Policy start = purchase + 365 days
start_dates = purchase_dates + pd.Timedelta(days=365)

# Policy end based on tenure
end_dates = start_dates + pd.to_timedelta(tenure*365, unit="D")

policy_df = pd.DataFrame({
    "Customer_ID": customer_id,
    "Vehicle_ID": vehicle_id,
    "Vehicle_Value": vehicle_value,
    "Premium": premium,
    "Policy_Purchase_Date": purchase_dates,
    "Policy_Start_Date": start_dates,
    "Policy_End_Date": end_dates,
    "Policy_Tenure": tenure
})

# Save policy dataset
policy_df.to_csv("policy_sales_data.csv", index=False)

# -----------------------------
# PART 2 : CLAIMS DATA
# -----------------------------

claims = []

claim_id = 1

# ---------- Claims in 2025 ----------
for idx, row in policy_df.iterrows():

    purchase_day = row["Policy_Purchase_Date"].day

    if purchase_day in [7,14,21,28]:

        if np.random.rand() <= 0.30:

            claim_date = row["Policy_Start_Date"]

            # Check if policy active
            if claim_date <= row["Policy_End_Date"]:

                claims.append({
                    "Claim_ID": claim_id,
                    "Customer_ID": row["Customer_ID"],
                    "Vehicle_ID": row["Vehicle_ID"],
                    "Claim_Amount": 10000,
                    "Claim_Date": claim_date,
                    "Claim_Type": 1
                })

                claim_id += 1

# ---------- Claims in 2026 ----------
four_year_policies = policy_df[policy_df["Policy_Tenure"] == 4]

eligible = four_year_policies.sample(frac=0.10)

dates_2026 = pd.date_range("2026-01-01","2026-02-28")

for i,row in eligible.iterrows():

    claim_date = np.random.choice(dates_2026)

    if claim_date <= row["Policy_End_Date"]:

        claims.append({
            "Claim_ID": claim_id,
            "Customer_ID": row["Customer_ID"],
            "Vehicle_ID": row["Vehicle_ID"],
            "Claim_Amount": 10000,
            "Claim_Date": claim_date,
            "Claim_Type": 2
        })

        claim_id += 1

claims_df = pd.DataFrame(claims)

# Save claims dataset
claims_df.to_csv("claims_data.csv", index=False)

print("Datasets generated successfully")