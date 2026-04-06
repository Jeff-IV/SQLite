import sqlite3
import pandas as pd

square = lambda n : n*n
print(square(2))

with sqlite3.connect("BASES DE DATOS\\northwind.db") as conn: #con with la conexión se cierra automaticamente (el cursor no libera recursos, aunque no se pueda volver a utilizar)
    conn.create_function("square", 1, square) #creando una función en sqlite. Parámetros: nombreDeLaFuncionEnSQLite, CantidadDeParametrosDeLaFuncion, FuncionDePython
    cursor = conn.cursor() #Creando un cursor (básicamente es con lo que podemos escribir codigo en la base de datos)
    cursor.execute('SELECT *, square(Price) FROM Products WHERE Price > 20') #Ejecutando una consulta en la bd
    results = cursor.fetchall() #Retorna la consulta hecha. (En este caso es una lista con todas las tuplas de información que cumplieron con la query)
    cursor.close()#liberamos los recursos del cursor
    print(results)
    results_df = pd.DataFrame(results) #Creamos un dataFrame con los datos retornados de la consulta con pandas

print(results_df)