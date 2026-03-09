import pandas as pd
import os

policy_path = "policy_sales_data.csv"

if os.path.exists(policy_path):
    policy = pd.read_csv(policy_path)
else:
    url = "https://drive.google.com/uc?export=download&id=1pItnMGZ_jhwLGJBYvLGLzcnAuZpFXhnT"
    policy = pd.read_csv(url)

claims = pd.read_csv("claims_data.csv")

policy["Policy_Purchase_Date"] = pd.to_datetime(policy["Policy_Purchase_Date"])
policy["Policy_Start_Date"] = pd.to_datetime(policy["Policy_Start_Date"])
policy["Policy_End_Date"] = pd.to_datetime(policy["Policy_End_Date"])
claims["Claim_Date"] = pd.to_datetime(claims["Claim_Date"])



### Question-1
total_premium = policy["Premium"].sum()
print("Total Premium Collected in 2024:", total_premium)

### Question-2
claims["Year"] = claims["Claim_Date"].dt.year
claims["Month"] = claims["Claim_Date"].dt.month

monthly_claims = claims.groupby(["Year","Month"])["Claim_Amount"].sum().reset_index()

print(monthly_claims)

### Question-3
merged = policy.merge(claims, on=["Customer_ID","Vehicle_ID"], how="left")

ratio_tenure = merged.groupby("Policy_Tenure").agg(
    total_premium=("Premium","sum"),
    total_claim=("Claim_Amount","sum")
)

ratio_tenure["claim_premium_ratio"] = ratio_tenure["total_claim"] / ratio_tenure["total_premium"]

print(ratio_tenure)

### Question-4
policy["Sales_Month"] = policy["Policy_Purchase_Date"].dt.month

merged = policy.merge(claims, on=["Customer_ID","Vehicle_ID"], how="left")

ratio_month = merged.groupby("Sales_Month").agg(
    total_premium=("Premium","sum"),
    total_claim=("Claim_Amount","sum")
)

ratio_month["claim_ratio"] = ratio_month["total_claim"] / ratio_month["total_premium"]

print(ratio_month)

### Question-5

claimed_vehicles = claims["Vehicle_ID"].unique()

remaining = policy[~policy["Vehicle_ID"].isin(claimed_vehicles)]

potential_liability = len(remaining) * 10000

print("Total Potential Claim Liability:", potential_liability)

### Question-6

policy["Tenure_Days"] = (policy["Policy_End_Date"] - policy["Policy_Start_Date"]).dt.days

policy["Daily_Premium"] = policy["Premium"] / policy["Tenure_Days"]

cutoff_date = pd.to_datetime("2026-02-28")

policy["Earned_Days"] = (
    (cutoff_date - policy["Policy_Start_Date"]).dt.days
).clip(lower=0)

policy["Earned_Days"] = policy[["Earned_Days","Tenure_Days"]].min(axis=1)

policy["Earned_Premium"] = policy["Daily_Premium"] * policy["Earned_Days"]

earned_premium = policy["Earned_Premium"].sum()

print("Earned Premium till Feb 28 2026:", earned_premium)

policy["Remaining_Days"] = policy["Tenure_Days"] - policy["Earned_Days"]

policy["Remaining_Premium"] = policy["Remaining_Days"] * policy["Daily_Premium"]

total_remaining = policy["Remaining_Premium"].sum()

monthly_expected = total_remaining / 46

print("Expected Monthly Premium:", monthly_expected)

###  Bonus Questions
### Question-1

merged = policy.merge(claims, on=["Customer_ID","Vehicle_ID"], how="left")

profit_analysis = merged.groupby("Policy_Tenure").agg(
    total_premium=("Premium","sum"),
    total_claim=("Claim_Amount","sum")
)

profit_analysis["profit"] = profit_analysis["total_premium"] - profit_analysis["total_claim"]

print(profit_analysis)

### Question-2
import matplotlib.pyplot as plt

claims["YearMonth"] = claims["Claim_Date"].dt.to_period("M")

monthly_claims = claims.groupby("YearMonth")["Claim_Amount"].sum()

monthly_claims.plot(kind="line", marker="o")

plt.title("Monthly Claim Trend")
plt.xlabel("Month")
plt.ylabel("Total Claim Amount")
plt.show()

### Question-3

total_claims = claims["Claim_Amount"].sum()

total_premium = policy["Premium"].sum()

loss_ratio = total_claims / total_premium

print("Loss Ratio:", loss_ratio)

### Question-4

total_policies = len(policy)

total_claims = len(claims)

claim_frequency = total_claims / total_policies

print("Current Claim Frequency:", claim_frequency)
future_frequency = claim_frequency * 1.05

future_claims = total_policies * future_frequency

future_claim_cost = future_claims * 10000

print("Estimated Future Claim Cost:", future_claim_cost)