import numpy as np
import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

from sklearn.ensemble import RandomForestRegressor


from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from sklearn.pipeline import Pipeline
from sklearn.model_selection import RandomizedSearchCV

# set global random seed for reproduce results
SEED = 42
np.random.seed(SEED)

# read in the cleaned data
df = pd.read_csv('data/CleanedBikeData.csv')

X = df.iloc[:, 1:]
y = df.bike_count

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=SEED)



# Create pipeline with param grid for RandomForest
pipe = Pipeline([
    ('Scaler', StandardScaler()),
    ('PCA', PCA()),
    ('RF', RandomForestRegressor(random_state=SEED)) 
])

param_grid = {'PCA__n_components': [2,4,6,8,10,12],   # try different values for PCA
              'RF__max_depth': [10,15,20,25,30],
              'RF__n_estimators': [100, 200, 300, 500]} 



# Train random forest model
model_grid = RandomizedSearchCV(pipe, param_distributions = param_grid, n_jobs=1, cv=5, n_iter=11, scoring='neg_mean_squared_error')
model_grid.fit(X_train, y_train)

# Save best models from each pods to pvc
pod_name = os.environ.get("HOSTNAME", "unknown")
joblib.dump(model_grid.best_estimator_, f'/data/rf_model_{pod_name}.pkl')


# View best model and best score
print("Best model score: ", model_grid.best_score_)
print("Best model params: ", model_grid.best_params_)

# View score
predicted_y = model_grid.predict(X_test)

print("Test MSE:", mean_squared_error(y_test, predicted_y))
print("Test RMSE:", np.sqrt(mean_squared_error(y_test, predicted_y)))
print("Test MAE:", mean_absolute_error(y_test, predicted_y))
print("Test R2:", r2_score(y_test, predicted_y))

