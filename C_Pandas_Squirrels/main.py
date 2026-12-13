import pandas

sq_dictionary = {"Fur Color": ["Gray", "Red", "Black"],
                 "Count": [2473, 392, 103]
}

sq_data = pandas.read_csv("Orig_Squirrel_Data.csv")
sq_data.to_dict()
# print(sq_data["Primary Fur Color"].value_counts())

data = pandas.DataFrame(sq_dictionary)
data.to_csv("new_squirrel_data_cvs")
