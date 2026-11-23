import pandas as pd

data = pd.read_csv("../data/raw_data.csv")

#print(data.shape)
#print(data.info())
#print(data.columns)

##print(data.describe())

#print(data.isnull().sum())

#print(data.isnull().sum().sum())

#print(data.isnull().mean() * 100)

#print(data[data['CustomerID'].isnull()].head())


#print(data.shape)

#print(data.drop_duplicates().shape)


#print(data.shape[0] - data.drop_duplicates().shape[0])

data['InvoiceDate'] = pd.to_datetime(
    data['InvoiceDate'],
    format='%Y-%m-%d %H:%M:%S',
    errors='coerce'
)

invalid_dates = data['InvoiceDate'].isna().sum()

print("Invalid dates:", invalid_dates)

print(data['InvoiceDate'].dtype)

data['Year'] = data['InvoiceDate'].dt.year
data['Month'] = data['InvoiceDate'].dt.month

#print(data[['InvoiceDate'  , 'Month', 'Year']].head() )

print(f"the negative of quantities : {(data['Quantity'] < 0).sum()}")
print("the negative of Unitprice : " , (data['UnitPrice'] < 0).sum())

print("for the negatives rows of Unitprice \n")
negative_unitprice_rows = data[data['UnitPrice'] < 0]
print(negative_unitprice_rows.head(10))


print("for the negative rows of Quantity\n")
negative_Quantity_rows = data[data['Quantity'] < 0]


cancelled_invoice = data[
    data['InvoiceNo'].astype(str).str.startswith('C')
]

print(f"Number of cancelled invoice : {len(cancelled_invoice)}")

print(f"Negative Quantity : {(cancelled_invoice['Quantity'] < 0).sum()}")

other_negative_rows = data[
    (data['Quantity'] < 0) & 
    (~data['InvoiceNo'].astype(str).str.startswith('C'))
]


print(other_negative_rows.head(10))
print("count rows in other negative rows : " , len(other_negative_rows))

#print(other_negative_rows['InvoiceNo'].value_counts().head(10).sort_values(ascending=True))

#print("\nMissing values : ")
#print(other_negative_rows.isnull().sum())
#print(f"\nZero unitprice records of ONR : {(other_negative_rows['UnitPrice'] == 0).sum()}" )

#tock_count = other_negative_rows['StockCode'].value_counts().head(16)

#Stock_count = Stock_count.rename_axis('StockCode').reset_index(name='appears')
#print(Stock_count)


#print("relationship between 4 columns")
#print(other_negative_rows[
 #   ['StockCode' , 'Description' , 'Quantity' , 'UnitPrice']
#].head(20))

last_letter_stockCod = other_negative_rows[
    other_negative_rows['StockCode'].astype(str).str.endswith(('B' , 'C'))
]
#rint(last_letter_stockCod[['StockCode' , 'Description' , 'Quantity', 'UnitPrice']].head(10))

#print("Total StockCode end with B or C : " , len(last_letter_stockCod))

stockCode_check = data[
    data['StockCode'] == '84952C'
]

print(stockCode_check[['StockCode'  , 'Description' , 'Quantity' , 'UnitPrice']].head(20))

print("total occurances 84952C : " , len(stockCode_check))

unique_stockCode = last_letter_stockCod['StockCode'].unique()
print("No.of unique StockCode : " , len(unique_stockCode))

stockCOde_Unique = data[
    data['StockCode'].isin(unique_stockCode)
]

print(stockCOde_Unique[['StockCode' , 'Description' , 'Quantity' , 'UnitPrice']].head(20))


StockCode_Summary = stockCOde_Unique.groupby('StockCode').agg(
    total_rows = ('StockCode' , 'size'), 
    description = ('Description', 'nunique'),
    negative_qantity_rows = ('Quantity' , lambda x : (x < 0).sum()),
    zero_price_rows = ('UnitPrice' , lambda x : (x == 0).sum()),
    nonzero_price_rows = ('UnitPrice' , lambda x : (x != 0).sum())
).reset_index()

print(StockCode_Summary.sort_values(by='total_rows' , ascending=False).head(30)
)