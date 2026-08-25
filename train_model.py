import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# 数据库连接
DB_USER = "root"
DB_PWD = "cm04040524"
DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_NAME = "pool_system"

engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PWD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4")

# 读取数据库全部数据
df = pd.read_sql("SELECT ph,free_chlorine_mg,turbidity_ntu,temp_c,risk_label FROM pool_water_data",con=engine)
print(f"读取数据集：{df.shape[0]}行")

# 划分特征与标签
X = df[["ph","free_chlorine_mg","turbidity_ntu","temp_c"]]
y = df["risk_label"]

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

# 训练随机森林
rf = RandomForestClassifier(n_estimators=100,random_state=42)
rf.fit(X_train,y_train)

y_pred = rf.predict(X_test)
print("测试集准确率：",accuracy_score(y_test,y_pred))
print(classification_report(y_test,y_pred))

# 保存训练好的模型到本地文件
joblib.dump(rf,"pool_rf_model.pkl")
print("模型已保存 pool_rf_model.pkl")
