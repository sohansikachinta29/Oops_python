class Driver:
    totalDrivers = 0
    def __init__(self, name, rating=0.0, driverId=0, is_Online = False):
        self.name = name
        self.rating = rating
        self.driverId = driverId
        self.is_Online = is_Online
        Driver.totalDrivers +=1
    def acceptRide(self, rideId):
        print(f"The driver {self.name} accepted the ride")
    @staticmethod
    def sayHello():
        print("HI")


if(__name__ == "__main__"):  
    d1=Driver("Ashok",4.5, 1234, False)
    print(d1.name)