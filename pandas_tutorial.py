import pandas as pd

mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 2]
}
myvar = pd.DataFrame(mydataset)
print(myvar)

# check version pandas
print(pd.__version__)

# dataframe
data = {
    "calories" : [420, 380, 450],
    "duration" : [50, 45, 50]
}

df = pd.DataFrame(data)
print(df)

# location row
print(df.loc[0])


print ("nahwan")

print ("nahwan 2")