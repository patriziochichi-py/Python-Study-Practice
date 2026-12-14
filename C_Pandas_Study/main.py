# with open("weather_data.csv") as weather_info:
#     weather_data = weather_info.readlines()

# import csv
#
# with open("weather_data.csv") as data:
#     final_data = csv.reader(data)
#     temperatures = []
#     for row in final_data:
#         if row[1] != "temp":
#             temperatures.append(int(row[1]))


import pandas

data = pandas.read_csv("weather_data.csv")
# print(data)
# print(data["temp"])

data_dict = data.to_dict()
# print(data_dict)
#
# temp_list = data["temp"].to_list()
# print(data["temp"].mean())
# print(data["temp"].max())
#
# print(data.condition)
#
# print(data[data.day == "Sunday"])
# print(data[data.temp == data.temp.max()])

monday = data[data.day == "Monday"]
monday_temp = monday.temp[0]
fahr_temp = monday_temp * 1.8 + 32
print(fahr_temp)

# How to create a dataframe from scratch
# Let's pretend we have a dictionary full of data
dictionary_full_of_data = {"blabla": "blabla"}
new_dataframe_dict = pandas.DataFrame(dictionary_full_of_data)

