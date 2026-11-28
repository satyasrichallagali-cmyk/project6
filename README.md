# Railway Fare and Reservation Calculator

## 1. Problem Statement
The Railway Fare and Reservation Calculator is designed to calculate train ticket fares for multiple passengers based on travel distance, distance-based fare slabs, travel classes, and age-based concessions. The system also includes reservation fees and calculates cancellation penalties according to predefined rules.

## 2. Objectives
- Calculate railway fares for multiple passengers.
- Apply different fare rates based on distance slabs.
- Calculate fares according to travel classes.
- Apply age-based concessions for eligible passengers.
- Include reservation charges.
- Calculate cancellation penalties.
- Generate a detailed passenger-wise fare statement.
- Calculate the total booking amount.

## 3. Input Requirements
The system accepts the following details:

- Passenger Name
- Passenger Age
- Travel Distance
- Number of Passengers
- Travel Class
- Reservation Fee
- Cancellation Details
- Applicable Concession Percentage
- Cancellation Penalty Rules

## 4. Fare Calculation
The railway fare is calculated using the following components:

- **Distance-Based Fare:** Charges calculated according to predefined distance slabs.
- **Travel Class Charges:** Different fare rates for different travel classes.
- **Age-Based Concessions:** Discounts provided to eligible passengers based on age criteria.
- **Reservation Fees:** Additional charges applied during ticket booking.
- **Cancellation Penalties:** Charges deducted according to predefined cancellation rules.

**Final Fare = Base Fare - Age-Based Concession + Reservation Fee**

**Refund Amount = Paid Fare - Cancellation Penalty**

## 5. Passenger Classification
Passengers are evaluated based on their age to determine eligibility for applicable concessions.

The system applies predefined age categories and concession percentages to calculate the final fare.

## 6. Cancellation Analysis
The system calculates cancellation penalties based on predefined rules, such as:

- Cancellation timing.
- Applicable penalty percentage.
- Fixed cancellation charges.
- Final refundable amount.

## 7. Technologies Used
- Programming Language: Python
- Concepts Used:
  - Variables and Data Types
  - Conditional Statements
  - Loops
  - Lists and Dictionaries
  - Functions
  - Arithmetic Operations
  - Input Validation
  - Sorting
  - String Formatting

## 8. Algorithm
1. Start the program.
2. Enter the number of passengers.
3. Accept passenger details.
4. Enter travel distance.
5. Select the travel class.
6. Calculate the base fare using distance slabs.
7. Apply travel class charges.
8. Check passenger age for concession eligibility.
9. Calculate applicable concessions.
10. Add reservation fees.
11. Calculate the final ticket fare for each passenger.
12. Check whether cancellation is requested.
13. Calculate cancellation penalties and refund amounts if applicable.
14. Display passenger-wise fare details.
15. Display the total booking amount.
16. Stop the program.

## 9. Expected Output
The program displays:
- Passenger details.
- Travel distance.
- Selected travel class.
- Distance-based fare.
- Age-based concessions.
- Reservation fees.
- Final fare for each passenger.
- Total reservation amount.
- Cancellation penalties.
- Refundable amount.

## 10. Conclusion
This project demonstrates how Python can be used to automate railway fare calculation and reservation management. It simplifies passenger-wise fare calculations, applies distance-based pricing and age-based concessions, and calculates cancellation penalties and refund amounts using predefined rules.
