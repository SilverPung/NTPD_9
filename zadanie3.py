from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("RDDExample") \
    .master("local[*]") \
    .getOrCreate()

sc = spark.sparkContext

print("\n=== ZADANIE 3: Praca z RDD ===")
rdd = sc.textFile("sales.csv")

header = rdd.first()
rdd_data = rdd.filter(lambda row: row != header)

parsed_rdd = rdd_data.map(lambda line: line.split(","))


# Count: Zliczenie wierszy z danymi
liczba_wierszy = parsed_rdd.count()
print(f"\nLiczba wierszy (bez nagłówka): {liczba_wierszy}")

# Map i Reduce: Suma wszystkich sprzedanych sztuk
suma_ilosci = parsed_rdd.map(lambda x: int(x[3])).reduce(lambda a, b: a + b)
print(f"Całkowita sprzedana ilość (suma): {suma_ilosci}")

spark.stop()