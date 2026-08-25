# 泳池水质风险智能评估系统｜AI产品经理Demo
> 项目定位：AI分类模型落地简易Web产品Demo，面向泳池运营人员，输入水质指标自动输出风险等级。
> 技术栈：Python / MySQL / FastAPI / RandomForest随机森林 / HTML前端
> ⚠️说明：数据集为仿真模拟数据，用于产品Demo演示，非真实采集业务数据。

## 📋项目简介
泳池日常运维需要根据pH、游离氯、浊度、水温判断水质安全风险。
本Demo完成一套完整AI应用闭环：数据集构建→模型训练→后端AI推理接口→Web交互页面。
模拟AI产品经理完整工作链路：需求分析、产品设计(PRD)、对接算法、对接后端接口、前端交互验证。

## ✨功能列表
1. 水质风险三分类预测：输入pH、游离氯、浊度、水温，输出低/中/高风险
2. AI模型评估：混淆矩阵、特征重要性分析，辅助理解模型判断逻辑
3. HTTP推理接口：FastAPI提供POST接口，可对接各类前端
4. Web可视化页面：表单录入参数，自动展示评估结果，风险等级自动变色提示
5. 数据集持久化：仿真数据存储MySQL数据库

## 📂项目目录结构
pool‑water‑risk‑demo/
├── dataset_gen.py          # 生成仿真数据集
├── swim_pool_water.csv     # 仿真原始数据集
├── csv_to_mysql.py         # csv 导入 mysql 脚本
├── train_model.py          # 训练随机森林模型，输出评估图表
├── pool_rf_model.pkl       # 训练完成 AI 模型文件
├── predict.py              # 本地脚本测试模型
├── main_api.py             # FastAPI 后端推理服务
├── draw_figure.py          # 绘制混淆矩阵、特征重要性图
├── index.html              # Web 前端交互页面
├── feature_importance.png  # 模型特征重要性图
├── confusion_matrix.png    # 混淆矩阵评估图
├── PRD‑泳池水质风险评估系统.md   # 产品需求文档（产品经理产出）
└── README.md               # 项目说明

## 🔧环境依赖
pandas
scikit‑learn
fastapi
uvicorn
pymysql
matplotlib
joblib

## 🚀本地启动步骤
1. 本地部署MySQL，创建对应数据库，修改脚本内数据库账号密码
2. 运行dataset_gen.py生成csv数据集
3. 运行csv_to_mysql.py将数据导入MySQL
4. 运行train_model.py训练模型，生成pkl模型与评估图片
5. 启动后端服务：`python main_api.py`
   - 接口文档地址：http://127.0.0.1:8000/docs
6. 双击index.html打开前端页面，输入参数完成风险评估

## 📷项目截图
>前端页面截图： ![img_1.png](img_1.png)
> fastapi接口文档截图：![img_2.png](img_2.png)![img_3.png](img_3.png)![img_4.png](img_4.png)
> 混淆矩阵图：![img_5.png](img_5.png)
> 特征重要性图：![img_6.png](img_6.png)

## 📌产品产出物
- PRD‑泳池水质风险评估系统.md：完整产品需求文档，包含业务背景、用户、需求、接口说明、原型说明
