

\# Lovely Tracker - Database Design



\## 1. Project Overview



Lovely Tracker is a multi-salon management and

customer booking application.



\## 2. User Roles



1\. Super Admin

2\. Shop Owner

3\. Shop Employee

4\. Customer



\## 3. Database



Database: PostgreSQL 16

Database Name: lovely\_tracker



\## 4. Main Tables



\### User Management

\- roles

\- users

\- shops

\- employees

\- customers



\### Shop Management

\- services

\- shop\_working\_hours

\- shop\_holidays

\- employee\_status



\### Appointment Management

\- appointments

\- appointment\_services

\- employee\_attendance



\### Business Management

\- invoices

\- payments

\- products

\- inventory

\- expenses



\### Platform Management

\- reviews

\- notifications

\- messages

\- product\_requests

\- audit\_logs



\## 5. Database Design Rules



\- Every table must have a primary key.

\- Use foreign keys to connect related tables.

\- Each shop must have isolated business data.

\- Passwords must be stored as secure hashes.

\- Use created\_at and updated\_at timestamps where needed.

\- Validate relationships at the database and backend levels.





\## 6. Core Table Design



\### 6.1 roles



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| role\_name | VARCHAR(50) | NOT NULL, UNIQUE |



Initial roles:

\- SUPER\_ADMIN

\- SHOP\_OWNER

\- SHOP\_EMPLOYEE

\- CUSTOMER



\### 6.2 users



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| role\_id | INTEGER | Foreign Key → roles.id |

| full\_name | VARCHAR(100) | NOT NULL |

| email | VARCHAR(150) | NOT NULL, UNIQUE |

| password\_hash | VARCHAR(255) | NOT NULL |

| is\_active | BOOLEAN | DEFAULT TRUE |

| created\_at | TIMESTAMP | NOT NULL |

| updated\_at | TIMESTAMP | NOT NULL |



\### 6.3 shops



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| owner\_user\_id | INTEGER | Foreign Key → users.id |

| shop\_name | VARCHAR(150) | NOT NULL |

| phone | VARCHAR(20) | NOT NULL |

| address | TEXT | NOT NULL |

| district | VARCHAR(100) | NOT NULL |

| city | VARCHAR(100) | NOT NULL |

| pincode | VARCHAR(10) | NOT NULL |

| approval\_status | VARCHAR(30) | NOT NULL |

| is\_active | BOOLEAN | DEFAULT TRUE |

| created\_at | TIMESTAMP | NOT NULL |

| updated\_at | TIMESTAMP | NOT NULL |



\### Relationships

\- One role can have many users.

\- One user can own multiple shops.

\- Each shop belongs to one owner.

\- Shop data must be isolated between different owners.





\## 7. Employee Table



\### employees



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| user\_id | INTEGER | Foreign Key → users.id, UNIQUE |

| shop\_id | INTEGER | Foreign Key → shops.id |

| employee\_code | VARCHAR(30) | UNIQUE |

| job\_title | VARCHAR(100) | NULL allowed |

| joining\_date | DATE | NULL allowed |

| employment\_status | VARCHAR(30) | DEFAULT 'ACTIVE' |

| created\_at | TIMESTAMP | NOT NULL |

| updated\_at | TIMESTAMP | NOT NULL |



\## 8. Customer Table



\### customers



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| user\_id | INTEGER | Foreign Key → users.id, UNIQUE |

| phone | VARCHAR(20) | NULL allowed |

| gender | VARCHAR(20) | NULL allowed |

| date\_of\_birth | DATE | NULL allowed |

| created\_at | TIMESTAMP | NOT NULL |

| updated\_at | TIMESTAMP | NOT NULL |



\## 9. Services Table



\### services



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| shop\_id | INTEGER | Foreign Key → shops.id |

| service\_name | VARCHAR(100) | NOT NULL |

| description | TEXT | NULL allowed |

| price | NUMERIC(10,2) | NOT NULL |

| duration\_minutes | INTEGER | NOT NULL |

| is\_active | BOOLEAN | DEFAULT TRUE |

| created\_at | TIMESTAMP | NOT NULL |

| updated\_at | TIMESTAMP | NOT NULL |



\### Relationships



\- One shop can have many employees.

\- One shop can have many services.

\- One user has at most one employee profile.

\- One user has at most one customer profile.

\- Each employee belongs to one shop.





\## 10. Appointments Table



\### appointments



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| shop\_id | INTEGER | Foreign Key → shops.id |

| customer\_id | INTEGER | Foreign Key → customers.id |

| employee\_id | INTEGER | Foreign Key → employees.id, NULL allowed |

| appointment\_date | DATE | NOT NULL |

| start\_time | TIME | NOT NULL |

| end\_time | TIME | NOT NULL |

| status | VARCHAR(30) | NOT NULL |

| notes | TEXT | NULL allowed |

| created\_at | TIMESTAMP | NOT NULL |

| updated\_at | TIMESTAMP | NOT NULL |



Possible statuses:

\- PENDING

\- CONFIRMED

\- IN\_PROGRESS

\- COMPLETED

\- CANCELLED

\- NO\_SHOW



\## 11. Appointment Services Table



\### appointment\_services



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| appointment\_id | INTEGER | Foreign Key → appointments.id |

| service\_id | INTEGER | Foreign Key → services.id |

| service\_price | NUMERIC(10,2) | NOT NULL |

| duration\_minutes | INTEGER | NOT NULL |



Note:

Store service\_price and duration\_minutes as booking-time snapshots.

Future service price changes should not affect old bookings.



\## 12. Employee Attendance Table



\### employee\_attendance



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| employee\_id | INTEGER | Foreign Key → employees.id |

| attendance\_date | DATE | NOT NULL |

| check\_in | TIMESTAMP | NULL allowed |

| check\_out | TIMESTAMP | NULL allowed |

| attendance\_status | VARCHAR(30) | NOT NULL |

| notes | TEXT | NULL allowed |

| created\_at | TIMESTAMP | NOT NULL |



Possible statuses:

\- PRESENT

\- ABSENT

\- HALF\_DAY

\- LEAVE



\### Relationships

\- One customer can make many appointments.

\- One shop receives many appointments.

\- One employee can handle many appointments.

\- One appointment can contain multiple services.

\- One employee can have many attendance records.





\## 13. Invoices Table



\### invoices



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| shop\_id | INTEGER | Foreign Key → shops.id |

| appointment\_id | INTEGER | Foreign Key → appointments.id, UNIQUE |

| invoice\_number | VARCHAR(50) | UNIQUE, NOT NULL |

| subtotal | NUMERIC(10,2) | NOT NULL |

| discount | NUMERIC(10,2) | DEFAULT 0 |

| tax\_amount | NUMERIC(10,2) | DEFAULT 0 |

| total\_amount | NUMERIC(10,2) | NOT NULL |

| invoice\_status | VARCHAR(30) | NOT NULL |

| created\_at | TIMESTAMP | NOT NULL |



\## 14. Payments Table



\### payments



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| invoice\_id | INTEGER | Foreign Key → invoices.id |

| amount | NUMERIC(10,2) | NOT NULL |

| payment\_method | VARCHAR(30) | NOT NULL |

| payment\_status | VARCHAR(30) | NOT NULL |

| transaction\_reference | VARCHAR(100) | NULL allowed |

| paid\_at | TIMESTAMP | NULL allowed |

| created\_at | TIMESTAMP | NOT NULL |



Payment methods:

\- CASH

\- UPI

\- CARD

\- ONLINE



Payment statuses:

\- PENDING

\- SUCCESS

\- FAILED

\- REFUNDED



\## 15. Products Table



\### products



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| product\_name | VARCHAR(150) | NOT NULL |

| description | TEXT | NULL allowed |

| category | VARCHAR(100) | NULL allowed |

| unit | VARCHAR(30) | NOT NULL |

| is\_active | BOOLEAN | DEFAULT TRUE |

| created\_at | TIMESTAMP | NOT NULL |



\## 16. Inventory Table



\### inventory



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| shop\_id | INTEGER | Foreign Key → shops.id |

| product\_id | INTEGER | Foreign Key → products.id |

| quantity | INTEGER | DEFAULT 0 |

| reorder\_level | INTEGER | DEFAULT 5 |

| purchase\_price | NUMERIC(10,2) | NOT NULL |

| selling\_price | NUMERIC(10,2) | NULL allowed |

| updated\_at | TIMESTAMP | NOT NULL |



Constraint:

\- UNIQUE(shop\_id, product\_id)



\## 17. Expenses Table



\### expenses



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| shop\_id | INTEGER | Foreign Key → shops.id |

| expense\_category | VARCHAR(100) | NOT NULL |

| amount | NUMERIC(10,2) | NOT NULL |

| description | TEXT | NULL allowed |

| expense\_date | DATE | NOT NULL |

| created\_at | TIMESTAMP | NOT NULL |



Example expense categories:

\- SALARY

\- RENT

\- ELECTRICITY

\- PRODUCT\_PURCHASE

\- MAINTENANCE



\### Relationships

\- One appointment can generate one invoice.

\- One invoice can have multiple payment records.

\- One product can be stocked by multiple shops.

\- Each shop maintains its own inventory.

\- One shop can record many expenses.





\## 18. Reviews Table



\### reviews



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| shop\_id | INTEGER | Foreign Key → shops.id |

| customer\_id | INTEGER | Foreign Key → customers.id |

| appointment\_id | INTEGER | Foreign Key → appointments.id |

| rating | INTEGER | NOT NULL, CHECK (1 to 5) |

| comment | TEXT | NULL allowed |

| created\_at | TIMESTAMP | NOT NULL |



\## 19. Notifications Table



\### notifications



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| user\_id | INTEGER | Foreign Key → users.id |

| title | VARCHAR(150) | NOT NULL |

| message | TEXT | NOT NULL |

| notification\_type | VARCHAR(50) | NOT NULL |

| is\_read | BOOLEAN | DEFAULT FALSE |

| created\_at | TIMESTAMP | NOT NULL |



\## 20. Messages Table



\### messages



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| sender\_user\_id | INTEGER | Foreign Key → users.id |

| receiver\_user\_id | INTEGER | Foreign Key → users.id |

| message | TEXT | NOT NULL |

| is\_read | BOOLEAN | DEFAULT FALSE |

| created\_at | TIMESTAMP | NOT NULL |



\## 21. Product Requests Table



\### product\_requests



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| shop\_id | INTEGER | Foreign Key → shops.id |

| product\_id | INTEGER | Foreign Key → products.id |

| requested\_quantity | INTEGER | NOT NULL |

| request\_status | VARCHAR(30) | NOT NULL |

| admin\_remarks | TEXT | NULL allowed |

| created\_at | TIMESTAMP | NOT NULL |

| updated\_at | TIMESTAMP | NOT NULL |



Request statuses:

\- PENDING

\- APPROVED

\- REJECTED

\- FULFILLED



\## 22. Audit Logs Table



\### audit\_logs



| Column | Data Type | Constraint |

|---|---|---|

| id | INTEGER | Primary Key |

| user\_id | INTEGER | Foreign Key → users.id |

| action | VARCHAR(100) | NOT NULL |

| entity\_type | VARCHAR(100) | NOT NULL |

| entity\_id | INTEGER | NULL allowed |

| details | JSONB | NULL allowed |

| created\_at | TIMESTAMP | NOT NULL |



\### Relationships

\- One shop can receive many reviews.

\- One customer can write many reviews.

\- One user can receive many notifications.

\- One user can send and receive many messages.

\- One shop can create many product requests.

\- Important user activities are recorded in audit logs.



