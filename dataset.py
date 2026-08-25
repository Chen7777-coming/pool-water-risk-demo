import random
import pandas as pd
from datetime import datetime, timedelta

# GB37488‑2019 游泳馆国标
# pH：7.0‑7.8；游离余氯0.3‑1.0mg/L；浊度≤1NTU；水温26‑28℃

total_rows = 12000
data_list = []
start_time = datetime(2026, 5, 1, 8, 0, 0)

for i in range(total_rows):
    # 时间：每次间隔5‑20分钟，模拟传感器定时采集
    current_time = start_time + timedelta(minutes=random.randint(5,20))
    start_time = current_time

    pool_id = random.choice([1,2,3]) # 3个泳池

    # 按70%/20%/10%分配样本
    r = random.random()
    if r < 0.7:
        # 低风险：全部指标落在合格区间
        ph = round(random.uniform(7.0,7.8),2)
        free_chlorine = round(random.uniform(0.3,1.0),2)
        turbidity = round(random.uniform(0.1,1.0),2)
        temp = round(random.uniform(26.0,28.0),1)
        risk_label = 0

    elif r <0.9:
        # 中风险：某一项轻微超出标准
        case = random.randint(0,3)
        if case ==0:
            ph = round(random.uniform(6.6,6.99),2)
        elif case ==1:
            ph = round(random.uniform(7.81,8.3),2)
        else:
            ph = round(random.uniform(7.0,7.8),2)

        if case ==1:
            free_chlorine = round(random.uniform(0.15,0.29),2)
        elif case ==2:
            free_chlorine = round(random.uniform(1.01,1.4),2)
        else:
            free_chlorine = round(random.uniform(0.3,1.0),2)

        turbidity = round(random.uniform(1.01,1.8),2) if case==3 else round(random.uniform(0.1,1.0),2)
        temp = round(random.uniform(24.5,29.5),1)
        risk_label =1

    else:
        # 高风险：至少一项严重超标
        ph = round(random.choice([random.uniform(5.8,6.5),random.uniform(8.4,9.2)]),2)
        free_chlorine = round(random.choice([random.uniform(0,0.14),random.uniform(1.5,2.3)]),2)
        turbidity = round(random.uniform(2.0,4.5),2)
        temp = round(random.uniform(22.0,31.0),1)
        risk_label =2

    row = {
        "collect_time": current_time.strftime("%Y-%m-%d %H:%M:%S"),
        "pool_id": pool_id,
        "ph": ph,
        "free_chlorine_mg": free_chlorine,
        "turbidity_ntu": turbidity,
        "temp_c": temp,
        "risk_label": risk_label
    }
    data_list.append(row)

df = pd.DataFrame(data_list)
df.to_csv("swim_pool_water.csv",index=False,encoding="utf‑8‑sig")
print("csv生成完成，共",len(df),"行")
print(df["risk_label"].value_counts())
