'inspecting rows'
select * from customers limit 10;
'describing rows'
describe customers;
'count total rows'
select count(*) as total_rows
from customers;
'check for duplicate customerID'
select customerID,count(*) as duplicate_count
from customers
group by customerID 
having count(*) > 1;
'check for missing values'
select count(*) as blank_totalcharges
from customers
where TotalCharges = '';

'total charges is null so i must convert them to zero '
update customers
set TotalCharges = '0'
where TotalCharges = '';
 

select count(*) as blank_gender
from customers
where gender = '';
SELECT COUNT(*) AS blank_contract
FROM customers
WHERE Contract = '';
SELECT COUNT(*) AS blank_paymentmethod
FROM customers
WHERE PaymentMethod = '';

'investigating the total charges'
select customerID,tenure,MonthlyCharges,TotalCharges
from customers
where TotalCharges='';

'handling missing data'
UPDATE customers
SET TotalCharges = '0'
WHERE TotalCharges = '';
select count(*) 
from customers
where TotalCharges = '';

'convert total charges to numeric type'
alter table customers
modify column TotalCharges decimal(10,2);

'check for impossible values like negative values'

select * from customers where MonthlyCharges <0;
select * from customers where tenure <0;
select * from customers where TotalCharges<0;

'check for categories'
select distinct churn 
from customers;
select distinct Contract
from customers;
select distinct InternetService
from customers;

'final validation'

select count(*) from customers;

