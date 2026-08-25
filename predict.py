import joblib
import pandas as pd

# 加载模型
model = joblib.load("pool_rf_model.pkl")

# 风险说明
risk_map = {0:"低风险",1:"中风险",2:"高风险"}

def predict_water(ph,free_chlorine_mg,turbidity_ntu,temp_c):
    data = pd.DataFrame([{
        "ph":ph,
        "free_chlorine_mg":free_chlorine_mg,
        "turbidity_ntu":turbidity_ntu,
        "temp_c":temp_c
    }])
    res = model.predict(data)
    return risk_map[int(res[0])]

# --------测试几组样例--------
if __name__ == "__main__":
    print(predict_water(7.4,0.42,0.22,27.0)) #正常
    print(predict_water(9.1,2.15,3.50,31.0)) #异常高风险
