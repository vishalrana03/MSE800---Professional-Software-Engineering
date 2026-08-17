from ucimlrepo import fetch_ucirepo 
  
# fetch dataset 
iris = fetch_ucirepo(id=53) 
  
# data (as pandas dataframes) 
X = iris.data.features 
y = iris.data.targets 

print("Total number of records in file: ", len(X))

print("Total number of different flowers:", y.nunique().iloc[0])

# Names of all different flowers
print("Names of different flowers:")
print(y.iloc[:, 0].unique())

# metadata 
# print(iris.metadata) 
  
# variable information 
# print(iris.variables) 
