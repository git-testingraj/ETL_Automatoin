import pandas as pd
import pyodbc
import oracledb
from sqlalchemy import create_engine
import logging

oracledb.init_oracle_client(lib_dir=r"C:\oraclexe\app\oracle\instantclient_19_29")

#logging file creation setup
logging.basicConfig(
    filename = "Logs/Ext_Trns_lod.log",
    filemode = 'a',
    format = '%(asctime)s-%(levelname)s-%(message)s',
    level = logging.INFO
)
logger = logging.getLogger(__name__)

#MSSQL DB Connection
db_conn = ("mssql+pyodbc://LAPTOP-R3E5KI54\SQLEXPRESS/ETL_Auto_Practice?"
           "driver=ODBC+Driver+17+for+SQL+Server")

mssql_engine = create_engine(db_conn)

#Oracle DB Connection
oracle_db_connection = create_engine("oracle+oracledb://ETL_Automation:ETL_Automation@localhost:1521/xe")

class DataExtraction:
    def Source_Sales_Data_load_into_stagg(self):
        logger.info('Source sales data is getting started loading into Stagging......')
        try:
            df = pd.read_csv(r'C:\Pycharm_Projects\ETL_Automation_Project\ETL_Development_Code\Source_File\sales_data_linux.csv')
            df.to_sql('Stagging_Sales_Data',mssql_engine,index = False)
            logger.info('Source sales data load into Stagging is successful')
        except Exception as e:
            logger.info('Source Sales data loading failed into Stagging.',e,exc_info = True)

    def Source_Supplier_data_load_into_stagg(self):
        logger.info('Source supplier data is getting started loading into Stagging')
        try:
            df = pd.read_json(r'C:\Pycharm_Projects\ETL_Automation_Project\ETL_Development_Code\Source_File\supplier_data.json')
            df.to_sql('Stagging_Supplier_Data',mssql_engine,index = False)
            logger.info('Source supplier data load into Stagging is successful.')
        except Exception as e:
            logger.info('Source supplier data loading failed into Stagging.',e,exc_info = True)

    def Source_Product_data_load_into_stagg(self):
        logger.info('Source supplier data is getting started loading into Stagging')
        try:
            df = pd.read_csv(r'C:\Pycharm_Projects\ETL_Automation_Project\ETL_Development_Code\Source_File\product_data.csv')
            df.to_sql('Stagging_product_data',mssql_engine,index = False)
            logger.info('Source supplier data load into Stagging is successful.')
        except Exception as e:
            logger.info('Source supplier data loading failed into Stagging.',e,exc_info = True)

    def Source_Inventory_data_load_into_stagg(self):
        logger.info('Source supplier data is getting started loading into Stagging')
        try:
            df = pd.read_xml(r'C:\Pycharm_Projects\ETL_Automation_Project\ETL_Development_Code\Source_File\inventory_data.xml')
            df.to_sql('Stagging_Inventory_data',mssql_engine,index=False)
            logger.info('Source supplier data load into Stagging is successful.')
        except Exception as e:
            logger.info('Source supplier data loading failed into Stagging.',e,exc_info=True)

    def Source_Stores_data_load_into_stagg(self):
        logger.info('Source Stores data is getting started loading into Stagging.')
        try:
            query = """select * from stores"""
            df = pd.read_sql(query,oracle_db_connection)
            df.to_sql('Stagging_Stores_Data',mssql_engine,index = False)
            logger.info('Source Stores data load into Stagging is successful.')
        except Exception as e:
            logger.info('Source Stores data loading failed into Stagging.',e,exc_info=True)

class DataTransformation():
    def Data_transform_Filtered_sales(self):
        logger.info('Transformation for Filtered sales table is started..')
        try:
            query = """select * from Stagging_Sales_Data
                        where sale_Date >= '2024-09-10'"""
            df = pd.read_sql(query,mssql_engine)
            df.to_sql('Filtered_Sales',mssql_engine,index = False)
            logger.info('Transformation for Filtered sales table is successful.')
        except Exception as e:
            logger.info('Transformation for Filtered sales table is failed.',e,exc_info = True)


if __name__ == "__main__":
    de = DataExtraction()
    dt = DataTransformation()
    de.Source_Inventory_data_load_into_stagg()
    de.Source_Stores_data_load_into_stagg()
    de.Source_Product_data_load_into_stagg()
    de.Source_Supplier_data_load_into_stagg()
    de.Source_Sales_Data_load_into_stagg()
    dt.Data_transform_Filtered_sales()


