import pandas as pd

df =pd.read_csv("order.csv")
print(df.head(5))
print("-=--------------")

big_order=df[df["amount"]>1000]
print(big_order)

region_sum=df.groupby("region")["amount"].sum()
print(region_sum)


status_count=df.groupby("status").size()
print(status_count)


customers=pd.read_csv("customers.csv")
print(customers)


merged=customers.merge(df,how="left",on="customer_id")
print(merged)