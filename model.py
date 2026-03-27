import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pickle


data = pd.DataFrame({
    'cgpa': [6.0, 7.1, 8.2, 5.5, 7.8, 9.0, 6.3, 8.5, 5.8, 7.4],
    'aptitude': [55, 72, 88, 60, 75, 95, 65, 85, 58, 78],
    'communication': [5, 7, 8, 5, 7, 9, 6, 8, 5, 7],
    'projects': [1, 2, 3, 1, 3, 4, 2, 3, 1, 3],
    'internships': [0, 1, 2, 0, 1, 2, 1, 2, 0, 1],
    'result': [0, 1, 1, 0, 1, 1, 1, 1, 0, 1]
})

X = data[['cgpa', 'aptitude', 'communication', 'projects', 'internships']]
y = data['result']

model = LogisticRegression()
model.fit(X,y)

pickle.dump(model,open('model.pkl','wb'))

print("Model trained and saved!")