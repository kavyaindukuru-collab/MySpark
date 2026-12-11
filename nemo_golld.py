a=[1,2]
print(a)
data=[(1,'Aj')]
schema=('ID','Name')
df=spark.createDataFrame(data,schema)
df.show()
df.printSchema()