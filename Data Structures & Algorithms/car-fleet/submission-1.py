class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # we sort reversed based on positions so we can form the fleets from the end, cause no car can move faster than the car closer to the position. We keep a monotonic descending stack of fleets. You compare the arriving time of the car with the fleet at the top. if the car would have arrive faster, it will become part of the fleet. If not, it will become a fleet itself
        p_s = sorted(zip(position, speed), reverse=True)
        fleet_stack = []

        for p, s in p_s:
            arrival_time = (target - p) / s
            if not fleet_stack or arrival_time > fleet_stack[-1]:
                fleet_stack.append(arrival_time)

        return len(fleet_stack)
