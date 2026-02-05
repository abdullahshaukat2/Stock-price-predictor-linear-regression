data = dataframe.copy()
data["ret1"] = np.log(data["Close"]).diff()

