#customer churn analysis - exploratory data analysis

#Dataset Overview

#Total customers 
select count(*) as total_customers 
from customers;

#Total churned customers
select count(*) as churned_customers
from customers
where churn ='yes';

# Active customers
select count(*) as Active_customers
from customers
where churn = 'No';

# Churn Rate
select round(
		sum(case when churn='yes' then 1 else 0 end) *100.0/count(*),
        2
	) as churn_rate_percentage
from customers;
#what percentage customers leave company ? 26.54

# customer Demographics

# gender distribution 
select gender,
	count(*) as total_customers
from customers 
group by gender;

#churn by gender
select gender,churn,count(*) as total_customers
from customers
group by gender,churn
order by gender,total_customers desc;
#do men or women churn more ? womens 

#senior citizen analysis
select SeniorCitizen,count(*) as total_customers
from customers
group by SeniorCitizen;

# churn by senior citizen 
select SeniorCitizen,churn,count(*) as total_customers
from customers
group by SeniorCitizen,churn;
#are senior citizen more likely to leave ? no they are less churn

# contract analysis 

#customers by contract type 
select Contract,count(*) as total_customers
from customers
group by Contract;

# churn  by contract 
select Contract,Churn,count(*) as total_customers
from customers
group by Contract,Churn
order by Contract;
#which contract has highest churn rate? month-to-month

# churn rate by contract
select Contract,round(
	sum(case when Churn='yes' then 1 else 0 end)* 100.0/count(*),
    2
)as churn_rate
from customers
group by Contract;

#internet service
select InternetService,count(*) as total_customers
from customers
group by InternetService;

#internet service churn 
select InternetService,churn,count(*) as total_customers
from customers
group by InternetService,churn;
#does internet service type affect churn ? yes fiber optic 

#payment Method
select PaymentMethod,count(*) as total_customers
from customers
group by PaymentMethod;

# payment churn rate percentage
select PaymentMethod,round(
	sum(case when Churn='yes' then 1 else 0 end)* 100.0 /count(*),
    2
	)as churn_rate
from customers	
group by PaymentMethod
order by churn_rate desc;
#which payment method has highest churn rate? electronic check

# Monthly charges
select churn,round(avg(MonthlyCharges),2) as average_monthly_charge
from customers
group by churn;
#do customers with higher monthly charges churn more? no

# Total charges
select churn,
	round(avg(TotalCharges),2) as average_total_charges
from customers
group by churn;

#Tenure
select churn,round(avg(tenure),2) as average_tenure
from customers
group by churn;

#tech support churn rate
select TechSupport,
	sum(case when Churn='yes' then 1 else 0 end)* 100.0/ count(*),


