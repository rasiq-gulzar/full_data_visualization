import pandas as pd
dataset={
    'name': ['John', 'Anna', 'Peter', 'Linda', 'John', 'Anna', 'Peter', 'Linda'],
    'age': [23, 25, 22, 21, 23, 25, 22, 21],
    'city': ['New York', 'Paris', 'Berlin', 'London', 'New York', 'Paris', 'Berlin', 'London'],
    'code': ['NY', 'PA', 'BE', 'LO', 'NY', 'PA', 'BE', 'LO'],
    'country': ['USA', 'France', 'Germany', 'UK', 'USA', 'France', 'Germany', 'UK'],
    'address': ['123 Main St', '456 Park Ave', '789 Broadway', '101 Oxford St', '123 Main St', '456 Park Ave', '789 Broadway', '101 Oxford St'],
    'phone': ['123-456-7890', '456-789-0123', '789-012-3456', '101-234-5678', '123-456-7890', '456-789-0123', '789-012-3456', '101-234-5678'],
    'email': ['abc@gmail.com','acd@gmail.com','aff@gmail.com','aee@gmail.com','abc@gmail.com','acd@gmail.com','aff@gmail.com','aee@gmail.com',],
    'password': ['1234','1234','1234','1234','1234','1234','1234','1234'],
    'pin': [1234, 1234, 1234, 1234, 1234, 1234, 1234, 1234],
    'ssn': [123456789, 123456789, 123456789, 123456789, 123456789, 123456789, 123456789, 123456789],
}

df=pd.DataFrame(dataset)
# print(df)
# print(df.head(2))
# print(df.tail(2))
# print(df.describe())
# print(df.shape)
# print(df.info())
#to access specific column
# print(df['name'])
# print(df[['name','age']])
# print(df[df['age']>22])
# df['salary']=[1000,2000,3000,4000,5000,6000,7000,8000]
# # print(df)
# df.drop('salary',axis=1,inplace=True) #axis=1 means column
# df.drop(2,axis=0,inplace=True) #deleting multiple rows from dataset 
# # df.drop(['name','age'],axis=1,inplace=True) #deleting multiple columns from dataset 
# print(df)

# df.sort_values('name',inplace=True)
# print(df)

# print(df.isnull())
# print(df.fillna(0,inplace=True))
# print(df['age'].std())
# print(df)
# df.loc[0,'age']=28
# print(df) 
# df.reset_index(drop=True,inplace=True) #
# print(df)
df.rename(columns={'name':'first_name','age':'years'},inplace=True)
print(df)