import pandas as pd


dict1={
    'cars': ['XUV','ALTO','SWIFT','WAGONR','XUV','ALTO','SWIFT','WAGONR'],
    'company': ['MARUTI','MARUTI','MARUTI','MARUTI','MARUTI','MARUTI','MARUTI','MARUTI'],
    'price': ['20L', '30L', '40L', '50L', '60L', '70L', '80L', '90L'],
}

car_df=pd.DataFrame(dict1)
# print(car_df)

#adding new column to the datafrome
#by insertion
car_df.insert(3,'color',['red','blue','green','yellow','red','blue','green','yellow']) 


#by copying
car_df.insert(2,'model',['2021','2022','2023','2024','2025','2026','2027','2028'])
# print(car_df)

car_df.insert(4,'manufacture date',car_df['model'])
# print(car_df)

#delete, pop, and drop of a column
# del car_df['model']
# car_df.pop('manufacture date')
new_car_data=car_df.drop(columns=['color'])
# print(new_car_data)
car_df.rename(columns={'cars':'car_name'},inplace=True)

dict2={
    'cars': ['XUV','ALTO','SWIFT','WAGONR','XUV','ALTO','SWIFT','WAGONR'],
    'company': ['MARUTI','MARUTI','MARUTI','MARUTI','MARUTI','MARUTI','MARUTI','MARUTI'],
    'price': ['20L', '30L', '40L', '50L', '60L', '70L', '80L', '90L'],
}

car_df2=pd.DataFrame(dict2)
# print(car_df2) 


# #concatenation
shop=pd.concat([car_df,car_df2])
print(shop)
shop.reset_index(inplace=True)
print(shop)

# #merging
student_data={
    'name': ['John', 'Anna', 'Peter'],
    'roll_no': [1, 2, 3],
    'address': ['123 Main St', '456 Park Ave', '789 Broadway']
    
}
student_marks={
    'roll_no': [1, 2, 3],
    'marks': [90, 80, 70],
    'grade': ['A', 'B', 'C']
}
data1=pd.DataFrame(student_data)
data2=pd.DataFrame(student_marks)
big_data=pd.merge(data1,data2,on='roll_no')
print(big_data)

batch_one={
    'name': ['John', 'Anna', 'Peter'],
    'roll_no': [1, 2, 3]
    
}

batch1_marks={
    'roll_no': [1, 2, 3],
    'marks': [90, 80, 70]
}
batch_two={
    'name': ['Kevin', 'Jarvis', 'Micheal'],
    'roll_no': [10, 11, 12],
    'marks': [90, 80, 70]
}

bacht2_marks={
    'roll_no': [10, 11, 12],
    'marks': [90, 80, 70]
}

batch1=pd.DataFrame(batch_one)
batch1_marks=pd.DataFrame(batch1_marks)
batch2=pd.DataFrame(batch_two)
batch2_marks=pd.DataFrame(bacht2_marks)

data1=pd.merge(batch1,batch1_marks,on='roll_no')
data2=pd.merge(batch2,batch2_marks,on='marks')
final_data=pd.concat([data1,data2])
print(final_data)