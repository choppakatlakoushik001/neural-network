import json
import pandas as pd

# import numpy as np
# from neural_network_qec import sinter_asymmetric_10x.csv

df = pd.read_csv("sinter_asymmetric_10x.csv")

# df['raw_ler'] = df['errors']/df['shots']

parsed_dicts = df["json_metadata"].apply(json.loads)

expanded_df = parsed_dicts.apply(pd.Series)
# print(expanded_df.value_counts())

df1 = pd.concat([df.drop(columns=["json_metadata"]), expanded_df], axis=1)
df2 = df1.drop(columns=["discards", "decoder", "custom_counts", "noise_model","strong_id"])
# df1['raw_ler'] = df1['errors'] / df1['shots']
#print(df2.head())
#print(df2.value_counts())


group_df = df2.groupby(["d", "p", "rounds"]).sum().reset_index()

group_df['raw_ler'] = group_df['errors']/group_df['shots']

#I calculated a standard error to check how much trustworthy is each row from the dataframe/csv
group_df['standard_error'] = (( group_df['raw_ler'] * (1 - group_df['raw_ler']) / group_df['shots']))**(1/2)

#Creating a boolean mask column to differentiate useful rows from others using standard_error
group_df['z'] = (0.5 - group_df['raw_ler']).abs() / group_df['standard_error']
group_df['mask'] = group_df['z'] <=2

#dropping True rows
group_df = group_df[group_df['mask']!=True]
print(group_df)


#print(group_df.value_counts())


# print(df1['discards'].unique())
# value_counts().sum())
