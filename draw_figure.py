import pandas as pd
import matplotlib.pyplot as plt
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
from sqlalchemy import create_engine

plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 数据库连接
DB_USER = "root"
DB_PWD = "cm04040524"
DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_NAME = "pool_system"
engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PWD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4")

df = pd.read_sql("SELECT ph,free_chlorine_mg,turbidity_ntu,temp_c,risk_label FROM pool_water_data", con=engine)
X = df[["ph","free_chlorine_mg","turbidity_ntu","temp_c"]]
y = df["risk_label"]
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = joblib.load("pool_rf_model.pkl")
y_pred = model.predict(X_test)

# 1.特征重要性图
feature_names = ["PH值","游离氯(mg/L)","浊度(NTU)","水温(℃)"]
importances = model.feature_importances_

plt.figure(figsize=(8,5))
plt.bar(feature_names, importances)
plt.title("特征重要性")
plt.tight_layout()
plt.savefig("feature_importance.png",dpi=300)
plt.close()

# 2.混淆矩阵
cm = confusion_matrix(y_test,y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm,display_labels=["低风险","中风险","高风险"])
disp.plot()
plt.title("混淆矩阵")
plt.tight_layout()
plt.savefig("confusion_matrix.png",dpi=300)
plt.close()

print("图片已生成：feature_importance.png、confusion_matrix.png")
