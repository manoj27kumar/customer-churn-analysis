#import the required libraries
import pandas as pd
import matplotlib.pyplot as plt
from database import engine

query = "SELECT * FROM customers"
df = pd.read_sql(query, engine)

#create churn count chart

df["Churn"].value_counts().plot(kind="bar")

plt.title("Customer Churn")
plt.xlabel("Churn")
plt.ylabel("Customers")

plt.tight_layout()
plt.show()

#monthly charges distribution 
plt.figure(figsize=(8,5))

plt.hist(df["MonthlyCharges"], bins=30)

plt.title("Monthly Charges Distribution")

plt.xlabel("Monthly Charges")

plt.ylabel("Customers")

plt.tight_layout()

from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
images_folder = project_root / "images"
images_folder.mkdir(exist_ok=True)

plt.savefig(images_folder / "monthly_charges.png")

plt.show()

#contract analysis
contract = df["Contract"].value_counts()

contract.plot(kind="bar")

plt.title("Customers by Contract")

plt.tight_layout()

plt.savefig("../images/contracts.png")

plt.show()

#internet service

internet = df["InternetService"].value_counts()

internet.plot(kind="bar")

plt.title("Internet Service")

plt.tight_layout()

plt.savefig("../images/internet_service.png")

plt.show()

#payment method

payment = df["PaymentMethod"].value_counts()

payment.plot(kind="bar")

plt.title("Payment Methods")

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig("../images/payment_methods.png")

plt.show()

#churn by contract

import pandas as pd

contract_churn = pd.crosstab(df["Contract"], df["Churn"])

contract_churn.plot(kind="bar")

plt.title("Churn by Contract")

plt.tight_layout()

plt.savefig("../images/churn_contract.png")

plt.show()

#average monthly charges

avg = df.groupby("Churn")["MonthlyCharges"].mean()

print(avg)

