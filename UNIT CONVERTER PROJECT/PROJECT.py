print("*"*55)
print("WELCOME TO THE UNIVERSAL UNIT CONVERTER")
print("*"*55)
print("A SMALL PYTHON TOOL FOR ACCURATE UNIT CONVERSIONS")
print("THIS UNIT CONVERTER CAN CONVERT THE FOLLOWING UNITS: "
"\n1. LENGTH\n2. WEIGHT\n3. TEMPERATURE\n4. TIME\n5. AREA\n6. SPEED\n7. DATA")
print("*"*55)
length={
    "nm": 10**-9,
    "um": 10**-6,
    "mm": 10**-3,
    "cm": 10**-2,
    "m": 1,
    "dam": 10,
    "hm": 10**2,
    "km": 10**3,
    "inch": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mile": 1609.344,

}
weight={
    "mg": 0.001,
    "g": 1,
    "kg": 1000,
    "tonne": 1000000,
    "oz": 28.3495,
    "lb": 453.592,
    "cg": 0.01,
    "dg": 0.1,
    "hg": 100,
    "dag": 10,
    "st": 907184.74,
    
}
temperature={
    "C": lambda x: x,
    "F": lambda x: (x - 32) * 5 / 9,
    "K": lambda x: x - 273.15,
    "R": lambda x: (x - 491.67) * 5 / 9
}
time = {
    "ms": 0.001,
    "sec": 1,
    "min": 60,
    "hr": 3600,
    "day": 86400,
    "week": 604800,
    "month": 2628000,
    "year": 31536000
}
area = {
    "sqmm": 0.000001,
    "sqcm": 0.0001,
    "sqm": 1,
    "sqkm": 1000000,
    "hectare": 10000,
    "acre": 4046.86
}
speed = {
    "mps": 1,
    "kmph": 0.277778,
    "mph": 0.44704,
    "knot": 0.514444
}
data = {
    "bit": 1,
    "byte": 8,
    "kb": 8000,
    "mb": 8000000,
    "gb": 8000000000,
    "tb": 8000000000000
}

def convert_length(value, from_unit, to_unit):
    return value * length[from_unit] / length[to_unit]

def convert_weight(value, from_unit, to_unit):
    return value * weight[from_unit] / weight[to_unit]

def convert_temperature(value, from_unit, to_unit):
    if from_unit == "F":
        value = (value - 32) * 5/9
    elif from_unit == "K":
        value = value - 273.15
    elif from_unit == "R":
        value = (value - 491.67) * 5/9

    if to_unit == "C":
        return value
    elif to_unit == "F":
        return value * 9/5 + 32
    elif to_unit == "K":
        return value + 273.15
    elif to_unit == "R":
        return (value + 273.15) * 9/5


def convert_time(value, from_unit, to_unit):
    return value * time[from_unit] / time[to_unit]

def convert_area(value, from_unit, to_unit):
    return value * area[from_unit] / area[to_unit]

def convert_speed(value, from_unit, to_unit):
    return value * speed[from_unit] / speed[to_unit]

def convert_data(value, from_unit, to_unit):
    return value * data[from_unit] / data[to_unit]

value = float(input("enter the value: "))
from_unit = input("from unit: ")
to_unit = input("to unit: ")

if from_unit in length and to_unit in length:
     print(convert_length(value, from_unit, to_unit))
elif from_unit in weight and to_unit in weight:
     print(convert_weight(value, from_unit, to_unit))
elif from_unit in temperature and to_unit in temperature:
     print(convert_temperature(value, from_unit, to_unit))
elif from_unit in time and to_unit in time:
     print(convert_time(value, from_unit, to_unit))
elif from_unit in area and to_unit in area:
     print(convert_area(value, from_unit, to_unit))
elif from_unit in speed and to_unit in speed:
     print(convert_speed(value, from_unit, to_unit))
elif from_unit in data and to_unit in data:
     print(convert_data(value, from_unit, to_unit))
else:
        print("invalid units")