# ======================== 100% 适配你的工业故障数据集 ========================
# 你的文件必须叫：data.csv 放在代码同一目录
# 字段：Temperature,Vibration,Pressure,Flow_Rate,Current,Voltage,Fault_Type
# ==========================================================================

import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------- 基础设置 --------------------------
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['figure.dpi'] = 300

# -------------------------- 1. 读取数据 --------------------------
df = pd.read_csv("data\Industrial_fault_detection.csv")

# 新增：正常(0) / 故障(1) 标签
df['is_fault'] = (df['Fault_Type'] != 0).astype(int)

# 核心参数
params = ['Temperature','Vibration','Pressure','Flow_Rate','Current','Voltage']

# -------------------------- 图1：故障类型数量分布 --------------------------
plt.figure(figsize=(8,5))
sns.countplot(x='Fault_Type', data=df, palette='viridis')
plt.title('图1：故障类型数量统计')
plt.xlabel('故障类型（0=正常）')
plt.ylabel('数量')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("图1_故障类型分布.png")
plt.close()

# -------------------------- 图2：不同故障类型参数均值对比 --------------------------
mean_df = df.groupby('Fault_Type')[params].mean()
plt.figure(figsize=(14,6))
mean_df.T.plot(kind='bar', ax=plt.gca())
plt.title('图2：不同故障类型的监测参数均值对比')
plt.xlabel('参数')
plt.ylabel('平均值')
plt.legend(title='故障类型')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("图2_故障类型参数均值.png")
plt.close()

# -------------------------- 图3：参数与故障相关性热力图 --------------------------
corr_data = df[params + ['is_fault']].corr()
plt.figure(figsize=(10,8))
sns.heatmap(corr_data, annot=True, cmap='RdBu_r', fmt='.2f', linewidths=0.5)
plt.title('图3：参数与故障相关性热力图')
plt.tight_layout()
plt.savefig("图3_相关性热力图.png")
plt.close()

# -------------------------- 图4：温度 vs 振动（正常/故障） --------------------------
plt.figure(figsize=(10,6))
sns.scatterplot(data=df, x='Temperature', y='Vibration', hue='is_fault', alpha=0.6)
plt.title('图4：温度-振动分布（0=正常，1=故障）')
plt.xlabel('温度')
plt.ylabel('振动')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("图4_温度振动散点图.png")
plt.close()

# -------------------------- 图5：正常 vs 故障 箱线图合集 --------------------------
plt.figure(figsize=(15,8))
for i, p in enumerate(params, 1):
    plt.subplot(2,3,i)
    sns.boxplot(x='is_fault', y=p, data=df)
    plt.title(f'{p} 对比')
plt.suptitle('图5：正常与故障设备参数分布箱线图', fontsize=16)
plt.tight_layout()
plt.savefig("图5_参数箱线图对比.png")
plt.close()

# -------------------------- 图6：电压分布对比（正常 vs 故障） --------------------------
plt.figure(figsize=(10,5))
sns.histplot(df[df['is_fault']==0]['Voltage'], bins=25, label='正常', color='blue', alpha=0.5)
sns.histplot(df[df['is_fault']==1]['Voltage'], bins=25, label='故障', color='red', alpha=0.7)
plt.title('图6：电压分布对比（正常 vs 故障）')
plt.xlabel('电压')
plt.ylabel('频次')
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("图6_电压分布.png")
plt.close()

# -------------------------- 图7：电流分布对比（正常 vs 故障） --------------------------
plt.figure(figsize=(10,5))
sns.histplot(df[df['is_fault']==0]['Current'], bins=25, label='正常', color='blue', alpha=0.5)
sns.histplot(df[df['is_fault']==1]['Current'], bins=25, label='故障', color='red', alpha=0.7)
plt.title('图7：电流分布对比（正常 vs 故障）')
plt.xlabel('电流')
plt.ylabel('频次')
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("图7_电流分布.png")
plt.close()

print("✅ 7张图表全部生成成功！")