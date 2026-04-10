import pandas as pd
import json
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
# # print(df)
# # value=df.at[0,'name']
# # print(value)  #it gives us specific cell of the dataset
# # value=df.iat[0,0] #it gives us specific cell of the dataset
# # print(value)
# # x=df.nunique() #it gives us the number of unique values in each column
# # print(x) 
#i want to change the column name

# y=df.value_counts() #it gives us the number of unique values in each column
# print(y)

# data=pd.read_json('C:\\Users\\RASIK AHMAD DAR\\Desktop\\python basics\\DE\pandas\\new.json')
# df=pd.DataFrame(data)
# print(df)

# with open('C:\\Users\\RASIK AHMAD DAR\\Desktop\\US-Senate-ep-popolo-v1.0.json', 'r', encoding='utf-8') as file:
#     converted = json.load(file)

# # Then write it back to the same file with proper formatting
# with open('C:\\Users\\RASIK AHMAD DAR\\Desktop\\US-Senate-ep-popolo-v1.0.json', 'w', encoding='utf-8') as file:
#     json.dump(converted, file, indent=4, sort_keys=True, ensure_ascii=False)
    
# print(data)
# df=pd.DataFrame(data)
# print(df)

# data=pd.read_json('C:\\Users\\RASIK AHMAD DAR\\Desktop\\US-Senate-ep-popolo-v1.0.json',)
# df=pd.DataFrame(data)
# print(df)

# print(df.head(10))