import pandas as pd

data = {
    "A":[1,2,2,1],
    "B":[3.1,4.2,1.5,6.3],
    "C":[800,150,400,210]
}

pandas_data_frame = pd.DataFrame(data)
pandas_data_frame["D"] = pandas_data_frame["A"] + pandas_data_frame["B"] + pandas_data_frame["C"]
print(pandas_data_frame)