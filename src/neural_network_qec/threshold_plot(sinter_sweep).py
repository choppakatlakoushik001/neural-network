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
# This CSV uses one decoder and noise model and has no discarded shots.
df2 = df1.drop(columns=["discards", "decoder", "custom_counts", "noise_model","strong_id"])
# df1['raw_ler'] = df1['errors'] / df1['shots']
#print(df2.head())
#print(df2.value_counts())


# Batch sizes vary, so pool the counts before dividing. Keep each round count separate.
group_df = df2.groupby(["d", "p", "rounds"]).sum().reset_index()

group_df['raw_ler'] = group_df['errors']/group_df['shots']

# Estimate the sampling error treating each shot as a logical success or failure.
group_df['standard_error'] = (( group_df['raw_ler'] * (1 - group_df['raw_ler']) / group_df['shots']))**(1/2)

# Flag rates within two standard errors of the 0.5 chance baseline.
group_df['z'] = (0.5 - group_df['raw_ler']).abs() / group_df['standard_error']
group_df['mask'] = group_df['z'] <=2

group_df = group_df[group_df['mask']!=True]
print(group_df)


#print(group_df.value_counts())


# print(df1['discards'].unique())
# value_counts().sum())
