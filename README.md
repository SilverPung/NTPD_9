# NTPD lab 9 

## Zadanie 1: Uruchomienie lokalnej instancji Apache Spark
Zamiast instalować cokolwiek bezpośrednio na Twoim systemie, całą wymaganą "lokalną" konfigurację przenieśliśmy do hermetycznego obrazu Dockerowego, 
wewnątrz którego automatycznie zainstalowaliśmy Javę i pakiet pyspark. 
Z kolei interaktywne wejście do uruchomionego kontenera (przez docker-compose exec) pozwoliło na 
bezpośrednie uruchomienie i ręczne zweryfikowanie poprawnego działania powłok spark-shell oraz pyspark
![img.png](images/img.png)
![img_1.png](images/img_1.png)
## Zadanie 2: Podstawowe operacje na DataFrame w PySpark
Został stworzyn plik CSV z syntetycznym, i danymi który został wczytany do skryptu który wykonał komplet wymaganych operacji analitycznych: 
wypisanie schematu i wyświetlenie tabeli, selekcję kolumn, filtrowanie rekordów po cenie oraz grupowanie z agregacją, 
a na koniec zapisał tak przetworzony zbiór danych w wydajnym formacie Parquet

![img_2.png](images/img_2.png)
![img_3.png](images/img_3.png)
![img_4.png](images/img_4.png)
![img_5.png](images/img_5.png)
![img_6.png](images/img_6.png)

## Zadanie 3: Praca z RDD w PySpark

W tym kroku zeszliśmy na niższy poziom abstrakcji, wczytując ten sam plik CSV jako RDD, 
co wymagało od nas ręcznego odfiltrowania nagłówka oraz sparsowania wierszy (podział po przecinku) za pomocą transformacji filter i map
Na przygotowanych w ten sposób danych wykonaliśmy akcję count, aby zliczyć wszystkie wiersze z wartościami, 
oraz użyliśmy operacji reduce, aby matematycznie zsumować kolumnę reprezentującą ilość sprzedanych sztuk

![img_7.png](images/img_7.png)
![img_8.png](images/img_8.png)