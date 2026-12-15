class Ride:
    def __init__(self, driver_name, distance_km):
        self.driver_name = driver_name
        self.distance_km = distance_km

    def calculate_fare(self):
        return 0

    def ride_type(self):
        return "Ride"

    def print_receipt(self):
        fare = self.calculate_fare()
        print(f"[{self.ride_type()}] Driver: {self.driver_name} | "
              f"{self.distance_km} km | Fare: {fare:,.0f} VND")


class BikeRide(Ride):
    def __init__(self, driver_name, distance_km):
        super().__init__(driver_name, distance_km)

    def calculate_fare(self):
        return 12000 + 4500 * self.distance_km

    def ride_type(self):
        return "Bike"


class CarRide(Ride):
    def __init__(self, driver_name, distance_km, seats):
        super().__init__(driver_name, distance_km)
        self.seats = seats

    def calculate_fare(self):
        if self.seats == 4:
            return 25000 + 10000 * self.distance_km
        else:  # 7 seats
            return 30000 + 13000 * self.distance_km

    def ride_type(self):
        return f"Car {self.seats}-seat"


class PremiumCarRide(CarRide):
    def calculate_fare(self):
        return CarRide.calculate_fare(self) * 1.2

    def ride_type(self):
        return f"Premium {self.seats}-seat"


# Test
rides = [
    BikeRide("An", 5),
    CarRide("Binh", 10, 4),
    CarRide("Chi", 8, 7),
    PremiumCarRide("Dung", 10, 4),
]
for r in rides:
    r.print_receipt()