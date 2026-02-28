import pandas as pd 
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
df = pd.read_excel("house_data.xlsx")
x = ([['area_sqft']])
y = ['house_price']
model = LinearRegression()
model.fit(x,y)
plt.scatter(x,y,label = 'actual data')
plt.plot(x,model.predict(x),label = 'regression line')
plt.xlabel("area_sqft")
plt.ylabel('house_price')
plt.title("simple linear regression house price predicition")
plt.legend()
plt.show()
print("thr hose price prediction")
area = float(input('enter the area of the sqft'))
predict_price = model.predict([[area]])[0]
print('/n estimated house pricr prediction {area}sqft = z{predicyed price :.2f}lakhs')
plt.scatter(x,y,label = "actual data")
plt.plot(x,model.predict(x),label = 'regression line')
plt.scatter(area,predict_price , s= 100, label = 'your input point')
plt.xlabel('area_sqft')
plt.ylabel('price_lakhs')
plt.title('house price prediction')
plt.legend()
plt.show()