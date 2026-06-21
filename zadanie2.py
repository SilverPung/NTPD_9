from pyspark.sql import SparkSession
import pyspark.sql.functions as F

spark = SparkSession.builder \
    .appName("DataFrameExample") \
    .master("local[*]") \
    .getOrCreate()

print("\n=== ZADANIE 2: Wczytanie danych ===")

df = spark.read.csv("sales.csv", header=True, inferSchema=True)

print("\n--- Schemat ---")
df.printSchema()

print("\n--- Wyświetlanie (show) ---")
df.show()

print("\n--- Selekcja kolumn (kategoria, cena) ---")
df.select("kategoria", "cena").show()

print("\n--- Filtrowanie (cena > 100) ---")
df.filter(df.cena > 100).show()

print("\n--- Grupowanie i agregacje ---")
df.groupBy("kategoria").agg(
    F.sum("ilosc").alias("laczna_ilosc"),
    F.avg("cena").alias("srednia_cena")
).show()

# Zapis do formatu Parquet
print("\n--- Zapisywanie do formatu Parquet ---")
df.write.mode("overwrite").parquet("output_parquet")
print("Zapisano w katalogu 'output_parquet'")

spark.stop()