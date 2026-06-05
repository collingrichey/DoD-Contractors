import pandas as pd
import sqlite3
import os

def csv_to_database(csv_file, conn, table_name):
   df = pd.read_csv(csv_file)
   df.columns = df.columns.str.strip().str.replace(' ', '_').str.replace('-', '_')
   
   df.to_sql(table_name, conn, if_exists='replace', index=False)
   print(f'Data from {csv_file} has been stored in the database under the table {table_name}.')
   
def main():
   if not os.path.exists('Database'):
      os.makedirs('Database')
   
   folder_path = 'DoD_Data'
   db_file = 'Database/DoD_Awards.db'
   conn = sqlite3.connect(db_file)
      
   for file in os.listdir(folder_path):
      if file.endswith('.csv'):
         csv_file = os.path.join(folder_path, file)
         table_name = os.path.splitext(file)[0]
         csv_to_database(csv_file, conn, table_name)
         print(f'{file} has been processed and stored in the {db_file}.')

   conn.commit()
   conn.close()

if __name__ == "__main__":
   main()
      
      