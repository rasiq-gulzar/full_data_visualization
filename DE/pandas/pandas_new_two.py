import pandas as pd
student_section_a={
    'studnet_id':[1,2,3,4,5],
    'name':['A','B','C','D','E'],
    'address':['Delhi','Mumbai','Kolkata','Chennai','Bangalore'],
    'class':['10th','10th','10th','10th','10th'],
    'section':['A','A','A','A','A']	
}

student_section_b={
    'studnet_id':[1,2,3,4,5],
    'name':['F','G','H','I','J'],
    'address':['Delhi','Mumbai','Kolkata','Chennai','Bangalore'],
    'class':['10th','10th','10th','10th','10th'],
    'section':['B','B','B','B','B']	
    
}

df1=pd.DataFrame(student_section_a)
df2=pd.DataFrame(student_section_b)
df1.insert(5,'roll_no',df1['studnet_id'])
df2.insert(5,'roll_no',df2['studnet_id'])
# print(df1)
df1.insert(6, 'dob',['01-01-2000','02-02-2000','03-03-2000','04-04-2000','05-05-2000'])
df2.insert(6, 'dob',['06-06-2000','07-07-2000','08-08-2000','09-09-2000','10-10-2000'])
# print(df1)
# print(df2)

student_section_a={
    'roll_no':[1,2,3,4,5],
    'marks':[75,85,80,90,78]
}

df3=pd.DataFrame(student_section_a)
# print(df3)

student_section_b={
    'roll_no':[1,2,3,4,5],
    'marks':[75,85,80,90,78]
}
df4=pd.DataFrame(student_section_b)
# print(df4)

over_all=pd.concat([df1,df2])
over_all.reset_index(drop=True,inplace=True)
print(over_all)
view1=pd.merge(df1,df3,on='roll_no')
view2=pd.merge(df2,df4,on='roll_no')
final=pd.concat([view1,view2])
print(final)