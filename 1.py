import psycopg2 , pandas as pd 
conn=psycopg2.connect (post= "localhost",port="5432",dbname="portgres",password="1234")
df=pd.read_sql("SELECT*FROM public.creditriskdata;",conn)
print(df)
conn.close()