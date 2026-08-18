
def next_house_number1(houses):
    global calls, last_house
    calls += 1
    if houses == []:
        return 'All Visited'
    
    if calls == 1:
        last_house = houses[0]
        houses.pop(0)
        return last_house
    else:
        diff = max(max(houses), last_house)
        next_house = 0
        next_house_idx = 0

        for i in range(len(houses)):
            diff_temp = abs(houses[i] - last_house)
            if diff_temp < diff:
                next_house = houses[i]
                next_house_idx = i
                diff = diff_temp
        
        last_house = next_house
        houses.pop(next_house_idx)
        return next_house


calls = 0 
last_house = 0
houses = [5, 10, 1, 11]
print(next_house_number1(houses))
print(next_house_number1(houses))
print(next_house_number1(houses))
print(next_house_number1(houses))