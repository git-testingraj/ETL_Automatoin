from sqlalchemy import create_engine
import pyodbc
import logging

#Logging configuration
logging.basicConfig(
    filename = "Logs/TargetLoad.log",
    filemode = "a",
    format = '%(asctime)s-%(levelname)s-%(message)s',
    level = logging.INFO
)
logger = logging.getLogger(__name__)

#DB Connection
db_connection = ("mssql+pyodbc://LAPTOP-R3E5KI54\SQLEXPRESS/ETL_Automation_Project?"
                 "driver=ODBC+Driver+17+for+SQL+Server")
sql_connection = create_engine(db_connection)

class TargetLoad:

    #1. Data load into Targat database Fact_sales
    def Target_Data_Load_fact_sales(self):
        logger.info("Data load in Target Fact sales table is getting start..")
        try:
            query = """insert into Target_fact_sales select sales_id,product_id,store_id,quantity,sales_amount as total_sales, sale_date from Inter_Sales_with_details"""
            with sql_connection.connect() as conn:
                logger.info(query)
                conn.execute(query)
                conn.commit()
                logger.info("Data load in Target Fact sales table is completed..")
        except Exception as e:
            logger.info("Error while data loading into Target fact sales table:",e,exc_info=True)


if __name__ == "__main__":
    dl = TargetLoad()
    dl.Target_Data_Load_fact_sales()