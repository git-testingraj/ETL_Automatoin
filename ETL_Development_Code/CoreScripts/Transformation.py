import pandas as pd
from sqlalchemy import create_engine
import pyodbc
import logging

#MSSQL DB Config
mssql_conn = ("mssql+pyodbc://LAPTOP-R3E5KI54\SQLEXPRESS/ETL_Automation_Project?"
              "driver=ODBC+Driver+17+for+SQL+Server"
              )
engine_conn = create_engine(mssql_conn)

#Logger configuration
logging.basicConfig(
    filename = "Logs/etl_transform.log",
    filemode="a",
    format='%(asctime)s-%(levelname)s-%(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

class DataTransformation:
    #1. Transformation for Intermediate filter sales data
    def transformation_filtered_sales_data(self):
        logger.info("Transformation for Intermediate filter sales data is started..")
        try:
            df = pd.read_sql("""select * from stagging_sales where sale_date >= '2024-09-10'""",engine_conn)
            df.to_sql('Inter_filtered_sales',engine_conn,index=False)
            logger.info("Data load for Intermediate filter sales table is completed.")
        except Exception as e:
            logger.info("Error while performing Transformation for Intermediate filter sales table:",e,exc_info=True)

    #2. Transformation for Inter High sales data
    def transformation_High_sales_data(self):
        logger.info("Transformation for Intermediate High sales data is started..")
        try:
            df = pd.read_sql("""select * from stagging_sales where region = 'High'""", engine_conn)
            df.to_sql('Inter_High_Sales', engine_conn, index=False)
            logger.info("Data load for Intermediate High sales table is completed.")
        except Exception as e:
            logger.info("Error while performing Transformation for Intermediate High sales table:", e,exc_info=True)

    #3. Transformation for Inter Low sales data
    def transformation_Low_sales_data(self):
        logger.info("Transformation for Intermediate Low sales data is started..")
        try:
            df = pd.read_sql("""select * from stagging_sales where region = 'Low'""",engine_conn)
            df.to_sql('Inter_Low_Sales',engine_conn,index=False)
            logger.info("Data load for Intermediate Low sales table is completed.")
        except Exception as e:
            logger.info("Error while performing Transformation for Intermediate Low sales table:",e,exc_info=True)

    #4. Transformation for Inter Monthly Sales Summary data
    def transformation_Inter_Monthly_Sales_Summary_data(self):
        logger.info("Transformation for Intermediate Monthly Sales Summary data is started..")
        try:
            df = pd.read_sql("""select product_id, year(sale_date) as year, month(sale_date) as month, sum(quantity*price) as total_sales
                                    from Inter_filtered_sales group by product_id, year(sale_date), month(sale_date)""",engine_conn)
            df.to_sql('Inter_Monthly_Sales_Summary',engine_conn,index=False)
            logger.info("Data load for Intermediate Inter Monthly Sales Summary table is completed.")
        except Exception as e:
            logger.info("Error while performing Transformation for Inter Monthly Sales Summary table:",e,exc_info=True)

    #5. Transformation for Inter Monthly Sales Summary data
    def transformation_Inter_Sales_with_details_data(self):
        logger.info("Transformation for Intermediate Sales with details data is started..")
        try:
            df = pd.read_sql("""select s.sales_id, s.quantity, s.price, (s.quantity*s.price) as sales_amount, s.sale_date, p.product_id, p.product_name,
                                    st.store_id, st.store_name
                                    from stagging_stores st join stagging_sales s
                                    on st.store_id = s.store_id
                                    join stagging_product p
                                    on s.product_id = p.product_id""",engine_conn)
            df.to_sql('Inter_Sales_with_details',engine_conn,index=False)
            logger.info("Data load for Intermediate Inter Sales with details table is completed.")
        except Exception as e:
            logger.info("Error while performing Transformation for Inter Sales with details table:",e,exc_info=True)

    # 6. Transformation for Inter aggregated inventory level data
    def transformation_Inter_aggregated_inventory_level_data(self):
        logger.info("Transformation for Inter aggregated inventory level data is started..")
        try:
            df = pd.read_sql("""select store_id, sum(quantity_on_hand) as total_inventory
                                    from stagging_inventory group by store_id""", engine_conn)
            df.to_sql('Inter_aggregated_inventory_level', engine_conn, index=False)
            logger.info("Data load for Intermediate aggregated inventory level table is completed.")
        except Exception as e:
            logger.info("Error while performing Transformation for Inter aggregated inventory level table:", e,exc_info=True)


if __name__ == "__main__":
    dt = DataTransformation()
    dt.transformation_filtered_sales_data()
    dt.transformation_High_sales_data()
    dt.transformation_Low_sales_data()
    dt.transformation_Inter_Monthly_Sales_Summary_data()
    dt.transformation_Inter_Sales_with_details_data()
    dt.transformation_Inter_aggregated_inventory_level_data()
