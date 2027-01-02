
class UndergroundSystem:

    def __init__(self):
        self.check_ins = {}
        self.journeys = {}

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        # Store starting station and check-in time
        self.check_ins[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        # Get check-in information
        startStation, startTime = self.check_ins.pop(id)

        # Calculate travel time
        travelTime = t - startTime

        # Create station pair
        route = (startStation, stationName)

        # Update total time and number of trips
        if route not in self.journeys:
            self.journeys[route] = [0, 0]

        self.journeys[route][0] += travelTime
        self.journeys[route][1] += 1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        # Get total travel time and number of trips
        totalTime, trips = self.journeys[(startStation, endStation)]

        # Calculate average travel time
        return totalTime / trips
