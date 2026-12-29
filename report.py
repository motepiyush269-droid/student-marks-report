import numpy as np 
import pandas as pd 


df = pd.read_csv("student.csv")
# print(df)

df ["science"] = df["science"].fillna(df["science"].mean())
print(df)

df ["average"] = df[["maths","science","english"]].mean(axis=1)
print(df)

df["result"] = np.where(df["average"] >= 40,"pass","fail")
print(df)


# topper = df[["marks"]].idxmax()
# print(df.loc[topper,["name"]])

topper = df["average"].idxmax()
print(df.loc[topper,"name"])

fail =    df["average"].idxmin()
print(df.loc[fail,["name"]])

fail = (df[df["average"] < 40])
print(fail)

df.to_csv("report.csv",index=False)