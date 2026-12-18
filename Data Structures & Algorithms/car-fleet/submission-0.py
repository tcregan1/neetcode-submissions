from typing import List

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        combined_cars = list(zip(position, speed))
        
        # Sort cars by position in DESCENDING order (closest to target first)
        combined_cars.sort(key = lambda x: x[0], reverse=True)
        
        # Calculate the time for all cars to reach the target
        # Time = (Distance to Target) / Speed
        times = []
        for p, s in combined_cars:
            time_to_target = (target - p) / s
            times.append(time_to_target)

        # We can use a single variable (max_time) instead of a full stack 
        # to track the arrival time of the current fleet leader.
        fleet_count = 0
        max_time = 0.0

        # Iterate through the calculated times (from the car closest to target)
        for time in times:
            # If the current car's arrival time is greater than the current leader's time, 
            # it means the car will arrive LATER than the leader and thus forms a NEW fleet.
            if time > max_time:
                fleet_count += 1
                max_time = time  # This new car is now the leader of the new fleet
            
            # If time <= max_time, the car catches up to the leader and joins the existing fleet.
            # We do nothing in this case, and max_time remains the leader's time.

        return fleet_count