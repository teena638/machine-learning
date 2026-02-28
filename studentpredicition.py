import pandas as pd 
import matplotlib.pyplot as plt 
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score,precision_score
data = {'quiz1 = [7,3,9,6,]'}
df = pd.DataFrame(data)
x = df['quiz1','quiz ']
y_reg = df['final score']
reg_model = LinearRegression()
reg_model.fit(x,y_reg)
y_pred = reg_model.predict(y_reg)
acc = accuracy_score(y_reg,y_pred)*100
pre = precision_score(y_reg,y_pred)*100
print("accuracy_score :{acc:.2f}%")
print(f'precision_score :{pre:.2f}%')
