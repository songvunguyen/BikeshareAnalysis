import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

from sklearn.ensemble import RandomForestClassifier


from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from sklearn.pipeline import Pipeline
from sklearn.model_selection import RandomizedSearchCV
from sklearn.metrics import classification_report, confusion_matrix, f1_score

# set global random seed for reproduce results
SEED = 42
np.random.seed(SEED)

# read in the cleaned data
df = pd.read_csv('data/CleanedBikeData.csv')

X = df.iloc[:, 1:]
y = df.bike_count

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, stratify=y, random_state=SEED)



# Create pipeline with param grid for RandomForest
pipe = Pipeline([
    ('Scaler', StandardScaler()),
    ('PCA', PCA()),
    ('RF', RandomForestClassifier(random_state=SEED)) 
])

param_grid = {'PCA__n_components': [2,4,6,8,10,12],   # try different values for PCA
              'RF__max_depth': [10,15,20,25,30],
              'RF__n_estimators': [100, 200, 300, 500]} 



# Train random forest model
model_grid = RandomizedSearchCV(pipe, param_distributions = param_grid, n_jobs=5, cv=5, n_iter=27, scoring='f1')
model_grid.fit(X_train, y_train)


# View best model and best score
model_grid.best_score_
model_grid.best_params_

# View score
predicted_y = model_grid.predict(X_test)
mean_squared_error(y_test, predicted_y)

print(pd.DataFrame(confusion_matrix(y_test, predicted_y)))
print(classification_report(y_test, predicted_y))

print("Test MSE:", mean_squared_error(y_test, predicted_y))
print("F1 Score", f1_score(y_test, predicted_y))


# df.info()
# print(y.head())
