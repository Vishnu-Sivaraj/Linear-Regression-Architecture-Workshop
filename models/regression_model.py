from sklearn.linear_model import LinearRegression

class RegressionEngine:
    def __init__(self):
        self.models = {}
        self.coeffs = {}

    def train(self, df, axes_cols):
        for axis in axes_cols:
            X = df[['Elapsed']]
            y = df[f'{axis}_z']
            model = LinearRegression().fit(X, y)
            self.models[axis] = model
            self.coeffs[axis] = (model.coef_[0], model.intercept_)

    def predict(self, df, axis):
        return self.models[axis].predict(df[['Elapsed']])