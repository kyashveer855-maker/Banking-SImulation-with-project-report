import sqlite3
conobj=sqlite3.connect(database=("bank.sqlite"))
curobj=conobj.cursor()
query="""create table if not exists users(
acn integer primary key autoincrement,
Name text,
Pass text,
Email text,
Mob text,
Adhar text,
Age integer,
Bal float,
Gender text,
Opendate text
)"""
curobj.execute(query)
conobj.close()
print("table managed")