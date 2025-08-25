# Importing packages
import pandas as pd
import numpy as np

# Importing DataBase
df = pd.read_csv("bank_marketing.csv")

# Changing "." with "_" in column job
df["job"] = df["job"].str.replace(".", "")

# Changing "." to "_" and "unknown" to np.NaN in column educatin
df["education"] = df["education"].str.replace(".", "_", regex=False).replace("unknown", np.nan)

# Converting to boolean data type: 1 if "yes", otherwise 0 in column credit_default
df["credit_default"] = df["credit_default"].map({"yes": 1, "no": 0, "unknown":0}).astype(bool)

# Converting to boolean data type: 1 if "yes", otherwise 0 in column mortgage
df["mortgage"] = df["mortgage"].map({"yes": 1, "no": 0, "unknown":0}).astype(bool)

# Converting to boolean data type: 1 if "success", otherwise 0 in column previous_outcome
df["previous_outcome"] = df["previous_outcome"].map({"success":1, "failure":0, "nonexistent":0}).astype(bool)

# Converting to boolean data type: 1 if "yes", otherwise 0 in column campaign_outcome
df["campaign_outcome"] = df["campaign_outcome"].map({"yes":1, "no":0}).astype(bool)

# Creating a column last_contact_date from a combination of day, month and convert a column day for a string
df["last_contact_date"] = 2022 # Creating a new column "last_contact_date"
df["last_contact_date"] = df["last_contact_date"].astype(str) + "-" + df["month"].astype(str) + "-" + df["day"].astype(str) # Combining day and month in the new column
df["last_contact_date"] = pd.to_datetime(df["last_contact_date"]) # Converting "last_contact_date" for datetime()
df["last_contact_date"] = df["last_contact_date"].dt.strftime("%Y-%b-%d") # Converting using format YYYY-MM-DD

# Dropping columns "day" and "month"
df.drop(columns=["day", "month"],inplace=True)

# Creating client DataFrame
client_cols = ["client_id", "age", "job", "marital", "education", "credit_default", "mortgage"]
client = df[client_cols]

# Creating campaign DataFrame
campaing_cols = ["client_id", "number_contacts", "contact_duration", "previous_campaign_contacts", "previous_outcome", "campaign_outcome", "last_contact_date"]
campaing = df[campaing_cols]

# Creating economics DataFrame
economics_cols = ["client_id", "cons_price_idx", "euribor_three_months"]
economics = df[economics_cols]

# Saving the new DataFrames
client.to_csv("client.csv", index=False)
campaing.to_csv("campaign.csv", index=False)
economics.to_csv("economics.csv", index=False)

# imprimir a coluna job e education
# print(df.head())
# print(df[["job", "credit_default","mortgage", "previous_outcome", "campaign_outcome", "last_contact_date"]].head(10))
# print(df["campaign_outcome"].value_counts())
# print(df["last_contact_date"].dtype)
