#data base connection code
from sqlalchemy import create_engine

# Update the username and password
username = "root"
password = "root"
host = "localhost"
database = "customer_churn"

engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}/{database}"

)