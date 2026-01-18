import pandas as pd
from sqlalchemy import create_engine
import pyodbc
import oracledb
import logging
oracledb.init_oracle_client(lib_dir=r"C:\oraclexe\app\oracle\instantclient_19_29")

#Logger Configuration
logging.basicConfig(
    filename="Logs/etljob.log",
    filemode="a",
    format='%(asctime)s-%(levelname)s-%(message)s',
    level = logging.INFO
)
logger = logging.getLogger(__name__)

#create oracle database connection
oracle_eng = create_engine("oracle+oracledb://ETL_Automation:ETL_Automation@localhost:1521/xe")

#create MSSQL database connection
mssql_conn = ("mssql+pyodbc://LAPTOP-R3E5KI54\SQLEXPRESS/ETL_Automation_Project?"
              "driver=ODBC+Driver+17+for+SQL+Server")
eng_conn = create_engine(mssql_conn)

class DataExtraction:
    #1. Extract the sales data from linux server and load into MSSQL table
    def sales_data_extract_and_load_stage(self):
        logger.info("Sales data extraction started and loading data into stagging layer")
        try:
            df = pd.read_csv(r'C:\Pycharm_Projects\ETL_Automation_Project\ETL_Development_Code\Source_File\sales_data_linux.csv')
            df.to_sql("Stagging_sales",eng_conn,index = False)
            logger.info("Sales Data loaded successful")
        except Exception as e:
            logger.info("Error while Sales data loading into Stagging layer:", e, exc_info = True)


    #2. Extract the product data from local file and load into MSSQL table
    def product_data_extract_and_load_stage(self):
        logger.info("Product data extraction started and loading data into stagging layer")
        try:
            df = pd.read_csv(r'C:\Pycharm_Projects\ETL_Automation_Project\ETL_Development_Code\Source_File\product_data.csv')
            df.to_sql("Stagging_product",eng_conn,index = False)
            logger.info("Product Data loaded successful")
        except Exception as e:
            logger.info("Error while Product data loading into Stagging layer:", e, exc_info = True)


    #3. Extract the inventory data from local file and load into MSSQL table
    def inventory_data_extract_and_load_stage(self):
        logger.info("Inventory data extraction started and loading data into stagging layer")
        try:
            df = pd.read_xml(r'C:\Pycharm_Projects\ETL_Automation_Project\ETL_Development_Code\Source_File\inventory_data.xml',xpath=".//item")
            df.to_sql("Stagging_inventory",eng_conn,index = False)
            logger.info("Inventory Data loaded successful")
        except Exception as e:
            logger.info("Error while Inventory data loading into Stagging layer:", e, exc_info = True)

    #4. Extract the supplier data from local file and load into MSSQL table
    def supplier_data_extract_and_load_stage(self):
        logger.info("Supplier data extraction started and loading data into stagging layer")
        try:
            df = pd.read_json(r'C:\Pycharm_Projects\ETL_Automation_Project\ETL_Development_Code\Source_File\supplier_data.json')
            df.to_sql("Stagging_supplier",eng_conn,index = False)
            logger.info("Supplier Data loaded successful")
        except Exception as e:
            logger.info("Error while Supplier data loading into Stagging layer:", e, exc_info = True)

    #5. Extract the store data from oracle db and load into MSSQL table
    def stores_data_extract_and_load_stage(self):
        logger.info("Stores data extraction started and loading data into stagging layer")
        try:
            query = '''select * from stores'''
            df = pd.read_sql(query,oracle_eng)
            df.to_sql("Stagging_stores",eng_conn,index = False)
            logger.info("Stores Data loaded successful")
        except Exception as e:
            logger.info("Error while Stores data loading into Stagging layer:", e, exc_info=True)


if __name__ == "__main__":
    de = DataExtraction()
    de.sales_data_extract_and_load_stage()
    de.product_data_extract_and_load_stage()
    de.inventory_data_extract_and_load_stage()
    de.supplier_data_extract_and_load_stage()
    de.stores_data_extract_and_load_stage()

