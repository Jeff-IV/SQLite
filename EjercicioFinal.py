import sqlite3 
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("BASES DE DATOS\\northwind.db") #Conectando con la base de datos
#OBTENIENDO LOS 10 PRODUCTOS MÁS RENTABLES
#ALMACENANDO LA QUERY EN UNA VARIABLE 
query = '''
    SELECT ProductName, SUM(Price * Quantity) as Revenue 
    FROM OrderDetails od
    JOIN Products p ON p.ProductID = od.ProductID
    GROUP BY od.ProductID
    ORDER BY Revenue DESC
    LIMIT 10
''' #LA QUERY BÁSICAMENTE AGRUPA LOS 10 PRODUCTOS QUE MÁS RENTABILIDAD GENERAN

top_products = pd.read_sql_query(query, conn) #USAMOS PANDAS PARA TRANSFORMAR EL RESULTADO DE LA QUERY EN UN DATAFRAME
print(top_products) #MOSTRAMOS EL DATAFRAME DE LA QUERY

top_products.plot(x="ProductName", y="Revenue", kind="bar", figsize=(10,5), legend=False) #CREAMOS UN GRÁFICO DE BARRAS CON EL DATAFRAME

#PERSONALIZANDO EL GRÁFICO
plt.title("10 Productos más rentables") #TITULO DEL GRÁFICO
plt.xlabel("Productos") #TITULO DE X
plt.ylabel("Revenue")#TITULO DE Y
plt.xticks(rotation=90) #ROTAMOS LOS TEXTOS DE X 90 GRADOS PARA UNA MEJOR VISUALIZACIÓN
plt.show() #MOSTRAMOS EL GRÁFICO