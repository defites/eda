import numpy as np # linear algebra
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)
loadouts = pd.read_csv('kaggle/input/alone-tv-series/loadouts.csv')
print(loadouts.isnull().sum())