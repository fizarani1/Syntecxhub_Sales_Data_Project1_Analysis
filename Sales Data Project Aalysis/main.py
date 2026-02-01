import pandas as pd

df=pd.read_csv("RawSalesDataAnalysis.csv")
print(df)
df=df.rename(columns={'SP':'SalesPersn','RV':'Revenue','Hdeal':'HighDeal','Ldeal':'LowDeal','Mdeal':'MidDeal'})
print(df.head())

print(df.isnull().any())

print(df[df['Leads'].isna()==1])
df['Leads']=df['Leads'].fillna(0)
df['Span']=df['Span'].fillna(0)
df['Orders']=df['Orders'].fillna(0)
df['Deals']=df['Deals'].fillna(0)
df['Returns']=df['Returns'].fillna(0)
df['Revenue']=df['Revenue'].fillna(0)
df['ConvRate']=df['ConvRate'].fillna(0)
df['HighDeal']=df['HighDeal'].fillna(0)
df['LowDeal']=df['LowDeal'].fillna(0)
df['Clients']=df['Clients'].fillna(0)
df['Repeat']=df['Repeat'].fillna(0)
print(df)
print(df[df['SalesPersn']=='Faizan Malik'])
print(df.isnull().any())

print(df.duplicated())
duplicates=df[df['SalesPersn'].duplicated(keep=False)]
print(f"Duplicate Rows: {duplicates}")

matched=df[df['SalesPersn'].isin(['Ali Khan','Ayesha Noor','Hira Malik','Zain Abbas','Areeba Khan','Sufyan Malik','Maryam Riaz','Saba Khan','Sadia Malik','Rizwan Riaz'])]
print(f"Matced:{matched}")
df=df.drop_duplicates()
print(df)

after_drop_matched=df[df['SalesPersn'].isin(['Ali Khan','Ayesha Noor','Hira Malik','Zain Abbas','Areeba Khan','Sufyan Malik','Maryam Riaz','Saba Khan','Sadia Malik','Rizwan Riaz'])]
print(f"After drop matched:{after_drop_matched}")
print(df.duplicated())

span=df['Span'].str.split(pat='-')
print(span)

df['StartYear']=df['Span'].str.split(pat='-').str[0]
df['EndYear']=df['Span'].str.split(pat='-').str[1]
print(df)

df=df.drop(['Span'],axis=1)
print(df)

print(df.dtypes)

df=df.astype({'Orders':'int','Deals':'int','Returns':'int','Revenue':'int','Leads':'int','HighDeal':'int','LowDeal':'int','Clients':'int','Repeat':'int'})
print(df)
print(df.dtypes)
df['StartYear']=df['StartYear'].fillna(0)
df['EndYear']=df['EndYear'].fillna(0)
print(df)
df=df.astype({'StartYear':'int','EndYear':'int'})
print(df)
print(df.dtypes)
EmptyRows=pd.set_option('display.max_rows',None)
print(EmptyRows)
print(df)

df=df.drop([18,21,25,26,138,186,24,262,326,332],axis=0)
print(df)

df['Sales_Length']=df['EndYear']-df['StartYear']
print(df)

top_Sale=df['Sales_Length'].max()
df['Top_Sale']=top_Sale

avg_sale=df['Sales_Length'].mean()
df['Avg_Sale']=avg_sale

print(df.head())