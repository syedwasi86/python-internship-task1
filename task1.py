import requests 
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
params={"vs_currency":"usd","days":"7"}
response=requests.get(url,params=params)
data=response.json()

prices=data["prices"]
df=pd.DataFrame(prices,columns=["timestamps","price"])
df["timestamps"]=pd.to_datetime(df["timestamps"],unit="ms")

plt.figure(figsize=(10,5))
sns.lineplot(x="timestamps",y="price", data=df)
plt.title("Bitcoin Price (last 7 Days)")
plt.xlabel="Date"
plt.ylabel="Price (USD)"
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()