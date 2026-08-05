from driver import *
def main():
    d1=Driver()
    d1.name="Sohansika"
    d1.acceptRide(345)
    print(Driver.totalDrivers)

if __name__ == "__main__" :
    main()