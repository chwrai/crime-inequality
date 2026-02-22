import pingouin as pg
import matplotlib.pyplot as plt
import seaborn as sns
data = pg.read_dataset('multivariate')
X = data[['Fever', 'Pressure']]
print(pg.multivariate_normality(X, alpha=.05))
ax = sns.regplot(x='Fever',y='Pressure',data=X)
plt.show()

