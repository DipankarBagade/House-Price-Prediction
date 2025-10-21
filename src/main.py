import pandas as pd

train_df = pd.read_csv('../data/train.csv')
test_df = pd.read_csv('../data/test.csv')

print("Train Shape:", train_df.shape)
print("Test Shape:", test_df.shape)

print(train_df.head())
