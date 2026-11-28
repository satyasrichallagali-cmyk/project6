
print("RAILWAY FARE AND RESERVATION CALCULATOR")

passengers = int(input("Enter number of passengers: "))

total_fare = 0
passenger_details = []

for i in range(passengers):
    print("\nPassenger", i + 1)

    name = input("Enter passenger name: ")
    age = int(input("Enter age: "))
    distance = float(input("Enter journey distance in km: "))

    print("1. Sleeper Class")
    print("2. AC Class")
    choice = int(input("Select travel class: "))

    if distance <= 0 or age < 0:
        print("Invalid passenger details.")
        continue

    if choice == 1:
        rate = 1.50
        travel_class = "Sleeper"
    elif choice == 2:
        rate = 3.00
        travel_class = "AC"
    else:
        print("Invalid class selection.")
        continue

    fare = distance * rate

    if distance > 100:
        fare = fare + (fare * 0.10)

    concession = 0

    if age < 5:
        fare = 0
    elif age >= 60:
        concession = fare * 0.20
        fare = fare - concession

    reservation_fee = 40
    final_fare = fare + reservation_fee

    passenger_details.append(
        [name, age, travel_class, distance, final_fare]
    )

    total_fare = total_fare + final_fare

print("\n========== TICKET DETAILS ==========")

for details in passenger_details:
    name, age, travel_class, distance, amount = details

    print("\nPassenger:", name)
    print("Age:", age)
    print("Class:", travel_class)
    print("Distance:", distance, "km")
    print("Ticket Fare: Rs.", round(amount, 2))

print("\nTotal Reservation Amount: Rs.", round(total_fare, 2))

cancel = input("\nDo you want to calculate cancellation? (yes/no): ")

if cancel.lower() == "yes":
    penalty = total_fare * 0.10
    refund = total_fare - penalty

    print("Cancellation Penalty: Rs.", round(penalty, 2))
    print("Refund Amount: Rs.", round(refund, 2))

print("\nThank you for using Railway Calculator!")
