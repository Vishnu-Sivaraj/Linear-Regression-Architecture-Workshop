def normalize(df, axes_cols):
    for axis in axes_cols:
        min_val = df[axis].min()
        max_val = df[axis].max()
        df[axis] = (df[axis] - min_val) / (max_val - min_val)
    return df

def standardize(df, axes_cols):
    for axis in axes_cols:
        mean = df[axis].mean()
        std = df[axis].std()
        df[f'{axis}_z'] = (df[axis] - mean) / std
    return df