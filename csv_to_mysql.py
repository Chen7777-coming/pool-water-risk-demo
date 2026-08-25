import pandas as pd
from sqlalchemy import create_engine

# ========== 本机MySQL信息 ==========
DB_USER = "root"
DB_PWD = "cm04040524"
DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_NAME = "pool_system"
# ==========================================

engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PWD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4")

# 读取csv文件
df = pd.read_csv("./swim_pool_water.csv", encoding="utf-8-sig")

# 追加写入数据库
df.to_sql(
    name="pool_water_data",
    con=engine,
    if_exists="append",
    index=False,
    chunksize=1000
)

print(f"成功写入 {len(df)} 条记录")
