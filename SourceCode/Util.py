
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf
import pandas as pd
from sklearn.model_selection import TimeSeriesSplit, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_squared_error, mean_absolute_error 

ticker = "NVDA"
dataframe = yf.download(ticker, start="2015-01-01" , auto_adjust=True)
dataframe = dataframe.dropna()
print(dataframe.head())




