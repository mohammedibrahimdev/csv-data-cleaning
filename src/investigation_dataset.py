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

#print(stockCode_check[['StockCode'  , 'Description' , 'Quantity' , 'UnitPrice']].head(20))

#print("total occurances 84952C : " , len(stockCode_check))

unique_stockCode = last_letter_stockCod['StockCode'].unique()
print("No.of unique StockCode : " , len(unique_stockCode))

stockCOde_Unique = data[
    data['StockCode'].isin(unique_stockCode)
]

#print(stockCOde_Unique[['StockCode' , 'Description' , 'Quantity' , 'UnitPrice']].head(20))


StockCode_Summary = stockCOde_Unique.groupby('StockCode').agg(
    total_rows = ('StockCode' , 'size'), 
    description = ('Description', 'nunique'),
    negative_qantity_rows = ('Quantity' , lambda x : (x < 0).sum()),
    zero_price_rows = ('UnitPrice' , lambda x : (x == 0).sum()),
    nonzero_price_rows = ('UnitPrice' , lambda x : (x != 0).sum())
).reset_index()

#rint(StockCode_Summary.sort_values(by='total_rows' , ascending=False).head(30)
#)
print()

multiple_descriptions = StockCode_Summary[StockCode_Summary['description'] > 1]

#print("\nStockCode with Multiple Descriptions\n ")
#print(multiple_descriptions)

print("Total StockCodes : " , len(StockCode_Summary))

print("StockCode with multiple Description : ",len(multiple_descriptions))

print("Stockcode with one descriptions : " , (StockCode_Summary['description']==1).sum())
print("Stockcode with no or 0 description : " , (StockCode_Summary['description']== 0).sum())


multiple_stockcode = multiple_descriptions['StockCode']

description_check = stockCOde_Unique[
    stockCOde_Unique['StockCode'].isin(multiple_stockcode)
]

#print(description_check[
#    ['StockCode' , 'Description']
#].drop_duplicates().sort_values('StockCode'))

print("atuall rows : " , len(description_check))


suspicious_description = description_check[
    description_check['Description'].astype(str).str.contains('check|wet|rusty' , case=False , na=False)
]

print(suspicious_description.sort_values('InvoiceDate'))
print("suspicious descriptions rows : " , len(suspicious_description))

suspicious_Invoices_unique = suspicious_description['InvoiceNo'].unique()
print("totals rows of suspiciours invoice uniquely : " , len(suspicious_Invoices_unique))
print(suspicious_Invoices_unique)

#lets check with these unique invoiceNo in actual data

related_rows = data[
    data['InvoiceNo'].isin(suspicious_Invoices_unique)
]

print("Total related rows : ", len(related_rows))

print(related_rows.sort_values('InvoiceNo'))

print("Suspicious rows:", len(suspicious_description))

print(
    "Unique suspicious invoices:",
    suspicious_description['InvoiceNo'].nunique()
)

#customer_id investigation

missing_customer_id = data[data['CustomerID'].isna()]
available_customer_id = data[data['CustomerID'].notna()]

print("total rows of data : " , len(data))
print("missing CustomerId rows : " , len(missing_customer_id))
print("available CustomerID rows: " , len(available_customer_id))

print("missing customerID - Invoice prefix")
print(missing_customer_id['InvoiceNo'].astype(str).str.contains('C').value_counts())

#statistical summaries
print("Missing CustomerID - Quentity")
print(missing_customer_id['Quantity'].describe())

print("Missing CustomerID - Unitprice")
print(missing_customer_id['UnitPrice'].describe())

print("Missing CustomerID - Quantity categoriy")
print("positive quantities : " , (missing_customer_id['Quantity'] > 0).sum())
print("negative quantities : " , (missing_customer_id['Quantity'] < 0).sum())
print("Zero quantities  : " , (missing_customer_id['Quantity'] == 0).sum())

print("Missing customerID - UnitPrice category ")
print("positive unitprice : " , (missing_customer_id['UnitPrice'] > 0).sum())
print("negative unitprice : " , (missing_customer_id['UnitPrice'] < 0).sum())
print("zero unitprice : " , (missing_customer_id['UnitPrice'] == 0).sum())

print(pd.crosstab(
    missing_customer_id['Quantity'] < 0 , missing_customer_id['UnitPrice'] == 0
))

print("missing customer_ID - country distribution")
print(missing_customer_id['Country'].value_counts().head(16))


country_customer_analysis = (
    data.groupby('Country').agg(
        total_rows=('CustomerID' , 'size'),
        missing_customer = ('CustomerID' , lambda x : x.isna().sum())
    )
)

country_customer_analysis['missing_percentage'] = (country_customer_analysis['missing_customer']/
                                                   country_customer_analysis['total_rows'])* 100

#print(country_customer_analysis.sort_values('missing_percentage'  ,  ascending=False))

print("----country investigation----")

print("Total missing Country values : " , data['Country'].isna().sum())
print("Total uniques country : " , data['Country'].nunique())

print("---country distribution---")
#print(data['Country'].value_counts())

print("---country names quanlity---")
print("uniques country names : ")
#for country in sorted(data['Country'].unique()):
    #print(repr(country))



special_countries = [
    'Unspecified',
    'EIRE',
    'RSA',
    'European Community'
]

print(
    data[data['Country'].isin(special_countries)]
    .groupby('Country')
    .agg(
        total_rows=('InvoiceNo', 'size'),
        unique_invoices=('InvoiceNo', 'nunique'),
        unique_customers=('CustomerID', 'nunique')
    )
)


negative_qty_without_C = data[
    (data["Quantity"] < 0)  &
    (~data["InvoiceNo"].astype(str).str.startswith("C"))
]
print(negative_qty_without_C.shape)
#print(negative_qty_without_C["Description"].value_counts(dropna=False))
print(negative_qty_without_C["Description"].value_counts(dropna=False).head(20))
print(negative_qty_without_C["StockCode"].value_counts().head(20))

print("Original rows:", len(data))

print("Extra duplicate occurrences:", data.duplicated().sum())

print(
    "All rows belonging to duplicate groups:",
    data.duplicated(keep=False).sum()
)

duplicate_counts = data.value_counts(dropna=False)
print(duplicate_counts[duplicate_counts > 1].value_counts().sort_index())

zero_price = data[data["UnitPrice"] == 0]

print("Total zero UnitPrice:", len(zero_price))

print("\nCustomerID:")
print(zero_price["CustomerID"].isna().value_counts())

print("\nQuantity:")
print(zero_price["Quantity"].value_counts().sort_index())

print("\nInvoiceNo cancellation:")
print(
    zero_price["InvoiceNo"]
    .astype(str)
    .str.startswith("C")
    .value_counts()
)

zero_price_with_customer = zero_price[
    zero_price["CustomerID"].notna()
]

print("\nZero UnitPrice with available CustomerID:")
print(
    zero_price_with_customer[
        ["InvoiceNo", "StockCode", "Description",
         "Quantity", "UnitPrice", "CustomerID", "Country"]
    ].to_string(index=False)
)

print("\nQuantity classification:")
print("Negative:", (zero_price["Quantity"] < 0).sum())
print("Positive:", (zero_price["Quantity"] > 0).sum())
print("Zero:", (zero_price["Quantity"] == 0).sum())

negative_price = data[data["UnitPrice"] < 0]

print("Negative UnitPrice records:", len(negative_price))

print(
    negative_price[
        ["InvoiceNo", "StockCode", "Description",
         "Quantity", "UnitPrice", "CustomerID", "Country"]
    ].to_string(index=False)
)


missing_description = data[data["Description"].isna()]

print("Missing Description:", len(missing_description))

print("\nStockCode frequency:")
print(missing_description["StockCode"].value_counts().head(20))

print("\nQuantity classification:")
print("Positive:", (missing_description["Quantity"] > 0).sum())
print("Negative:", (missing_description["Quantity"] < 0).sum())
print("Zero:", (missing_description["Quantity"] == 0).sum())