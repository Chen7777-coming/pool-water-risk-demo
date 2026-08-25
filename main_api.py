from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
# 新增跨域中间件
from fastapi.middleware.cors import CORSMiddleware

# 实例化服务
app = FastAPI(title="泳池水质风险评估接口", version="1.0")

# 配置跨域，允许本地html访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 加载训练好的随机森林模型
model = joblib.load("pool_rf_model.pkl")
risk_map = {0: "低风险", 1: "中风险", 2: "高风险"}

# 请求体参数校验
class WaterParam(BaseModel):
    ph: float
    free_chlorine_mg: float
    turbidity_ntu: float
    temp_c: float

@app.post("/predict", summary="水质风险预测")
def predict(item: WaterParam):
    input_df = pd.DataFrame([{
        "ph": item.ph,
        "free_chlorine_mg": item.free_chlorine_mg,
        "turbidity_ntu": item.turbidity_ntu,
        "temp_c": item.temp_c
    }])
    pred = model.predict(input_df)
    pred_label = int(pred[0])
    return {
        "risk_code": pred_label,
        "risk_level": risk_map[pred_label],
        "input": item.model_dump()
    }

@app.get("/",summary="服务健康检查")
def root():
    return {"msg":"泳池水质风险评估服务已启动，请访问 /docs 查看接口文档"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
