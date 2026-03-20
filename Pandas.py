#data frame : the structure data
#create data frame

import pandas as pd
#df = pd.DataFrame([1,2,3], columns= ['column_name'])
#print(df)

'''Init signature :
pd.DataFrame(
    data=None,
    index 'Axes | None' = None,
    columns: 'Axes | None' = None,
    dtype: 'Dtype | None' = None,
    copy: 'bool | None' None,
) -> None'''



abc = {
    'name': ['abhishek', 'Arti', 'Anushka','kushagra','Naveen','Mahima','Rishabh'],
    'age': [16,34,25,23,45,23,55],

    'salary': [10000,15000,16000,20000,15000,16000,19000]
}


df = pd.DataFrame(abc)
#print(df)
#print(df.head(2))
#print(df.tail(3))
#print(df.shape). #to know columns and rows in data
#print(df.columns)
#print(df.rename(columns={'salary':'payment'}))
#print(df)
#print(df.rename(columns= {'salary':'payment'},inplace = True))
#print(df.describe()) #for stastical summary
#Q. create a co. where you have employee id, age, salary ,doj, min = 15 rows



'''abc = {
'name': ['Akash','abhishek', 'Arti', 'Anushka','kushagra','Naveen','Mahima','Rishabh','Raja','Anuj','Lucky','Prince','Ritesh','akhlak','Rustam'],
'age': [18,19,20,34,24,18,34,23,24,43,27,38,36,35,29],
'employe_id': [101,102,103,104,105,106,107,108,109,110,112,113,114,115],
'doj': [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],
'salary': [20000,32000,23000,24000,18000,140000,43000,1000000,45300,178000,345000,24000,56000,25000,56000],'''
'''for i in range (1,11):
    print(i)

#Question2.
i = 10
while i >= 1:
    print(i)
    i -= 1

#Question 3.
for i in range (1, 11):
    print(f"5 x {i} = {5*i}")

#Question 4.
i = 2
while i <= 20:
    print(i)
    i += 2


#Question 5.
rows = 10
for i in range (1,rows+1):
    for j in range(i):
        print("*", end= " ")
    print()
#Question 6.
















#PANDAS
import pandas as pd 
df = pd.DataFrame([1,2,3],columns = ['column_name'])
print(df)
print(type(df))




import pandas as pd
df = pd.DataFrame([20,25,30],columns = ['column_name'])
print(df)
print(type(df))

import pandas as pd
df = pd.DataFrame(["AIML A","AIML B","AIML C",20,25,30],columns = ['classes for aiml'])
print(df)
print(type(df))

import pandas as pd
data = {
    'Name': ['Abhishek', 'Arti', 'Anushka','Kushagra','Mudda','Raj','jayant'],
    'Age': [12,22,33,45,35,75,22],
    'Salary': [100000,120000,129888,65333,344444,564332,2400]
}
df = pd.DataFrame(data)
print(df)
print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.rename(columns= {'Salary':'Payment'}))

print(df.rename(columns= {'Salary':'Payment'},inplace = True))
print(df)
print(df)
print(df.info)#
print(df.describe())'''#for stastical summary

#Questions
'''import pandas as pd
data = {
    'id': ['10','11','12','13','14','15','16','17','18','19','20','21','22','23','24'],
    'age': [23,34,43,22,45,46,47,48,49,50,51,52,53,54,55],
    'salary': [12000,90000,80000,70000,60000,70000,90000,80000,56000,56700,65400,5433,654378,98600,876500],
    'doj':[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]'''
    
    
#}
#df = pd.DataFrame(data)
'''print(df)
print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.rename(columns= {'salary':'Payment'}))

print(df.rename(columns= {'Salary':'Payment'},inplace = True))
print(df)
print(df)
print(df.info)#
print(df.describe())
df.to_csv('data')'''
#print(df[['name']])
#print(df.loc[(df.name=='abhishek')&(df.salary<=5000)])
#print(df.iloc[0:5]).  #last value never be include in iloc

'''print(df['age']>=20)
print(df[df['age']>=20])
print(df[(df['age'] >= 24)& (df['salary']>=10000)])
#print(df_age_filter = df[df['age'] >=20])
print(df.where(df['age']>=25))

print(df.where(df['age']>=24,other = 'not eligible'))'''


#add new column

#df['Team']=['ceo','Hr','Cto','accountant','developer','Marketing','Boss']
#df
#print(df['Bonus']= df['salary']*0.2)

#print(df.loc[len(df)]=['XYZ',21,21000, 'it' 2000])
#df
print(len(df))

df.loc[3,'salary'] = 50000
print(df)

#update value -using column name
#print(df.loc[df.name== 'Rishabh','salary']=55000)
#delete value
df.drop(df[df.name == 'XYZ'].index)
df.drop('Bonus',axis=1)
df.drop('bonus',axis=


df=df.drop(df)













































