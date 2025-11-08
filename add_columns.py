import sqlite3

conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

# Add new columns to store_order table
cursor.execute('ALTER TABLE store_order ADD COLUMN full_name TEXT DEFAULT "Default Name";')
cursor.execute('ALTER TABLE store_order ADD COLUMN email TEXT DEFAULT "default@example.com";')
cursor.execute('ALTER TABLE store_order ADD COLUMN phone TEXT DEFAULT "0000000000";')
cursor.execute('ALTER TABLE store_order ADD COLUMN address_line_1 TEXT DEFAULT "Default Address";')
cursor.execute('ALTER TABLE store_order ADD COLUMN address_line_2 TEXT DEFAULT "";')
cursor.execute('ALTER TABLE store_order ADD COLUMN city TEXT DEFAULT "Default City";')
cursor.execute('ALTER TABLE store_order ADD COLUMN state TEXT DEFAULT "Default State";')
cursor.execute('ALTER TABLE store_order ADD COLUMN pincode TEXT DEFAULT "000000";')
cursor.execute('ALTER TABLE store_order ADD COLUMN country TEXT DEFAULT "India";')

conn.commit()
conn.close()
print('Added columns to Order table')
