"""Check the supplied public snapshots. Works offline with Python 3."""
import csv
import sqlite3
from pathlib import Path

db = sqlite3.connect(":memory:")
root = Path(__file__).resolve().parent
for filename, table in [('Annual-USDm','annual'), ('Menu-US','menu'), ('Quarterly-FY26','quarters'), ('Stores-FY26','stores')]:
    with (root / (filename + '.csv')).open(encoding='utf-8-sig',newline='') as source:
        data = csv.reader(source)
        names = next(data)
        cols = ['"' + n.replace('"','""') + '" NUMERIC' for n in names]
        db.execute(f"CREATE TABLE {table} ({', '.join(cols)})")
        db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' for _ in names)})", data)
def row(sql):
    return db.execute(sql).fetchone()
def check(message, query, expected):
    value = row(query)
    if value != expected:
        raise ValueError((message, value, expected))
    print(message, *value)
check('Unique drinks, mean sugar, mean kcal, mean caffeine',
      'SELECT count(DISTINCT id), round(avg(sugar),2), round(avg(kcal),2), round(avg(caff),1) FROM menu',
      (33,23.55,185.45,116.5))
check('Iced drinks and mean kcal', "SELECT count(*),round(avg(kcal),2) FROM menu WHERE prep='Iced'",(22,137.95))
check('Macchiato minus latte, sugar, kcal, caffeine',
      "SELECT b.sugar-a.sugar,b.kcal-a.kcal,b.caff-a.caff FROM menu a,menu b WHERE a.id='M06' AND b.id='M07'",(23,120,0))
check('FY26 stores', 'SELECT sum(Count) FROM stores',(41607,))
check('FY26 revenue and beverage sales in USD millions', 'SELECT Revenue,Beverage FROM annual WHERE FY=2026',(37910.6,22413.9))
check('FY26 quarterly sum in USD millions', 'SELECT round(sum(Revenue),1) FROM quarters',(37910.5,))
check('Years with unexplained differences', '''SELECT count(*) FROM annual WHERE
    abs(Revenue-Beverage-Food-Other)>0.01 OR
    abs(Revenue-NorthAmerica-International-ChannelDevelopment-Corporate)>0.01 OR
    abs(Revenue-US-China-OtherMarkets)>0.01''',(0,))
print('Category, sample size, average caffeine in mg')
for result in db.execute('SELECT cat,count(*),round(avg(caff),1) FROM menu GROUP BY cat ORDER BY avg(caff) DESC'):
    print(*result)
