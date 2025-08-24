def hotelcost(nights):
    return 140 * nights
def plane_ride_cost(city):
    if city=="Los Angeles":
        return 500
    elif city=="Phoenix":
        return 600
    elif city=="New York":
        return 550
    elif city=="San Antonio":
        return 650
def rental_car_cost(days):
    if days>=7:
        return days*40+50
    elif days>=3:
        return days*40+20
    else:
        return days*40
def trip_cost(city, days, spending_money):
    return rental_car_cost(days)+hotelcost(days-1)+plane_ride_cost(city)+spending_money
print("Cost of the car rental: ", rental_car_cost(7))
print("Cost of the hotel for 7 nights: ", hotelcost(7))
print("Cost of the plane ride to Los Angeles: ", plane_ride_cost("Los Angeles"))
print("Total trip cost: ", trip_cost("Los Angeles", 7, 600))