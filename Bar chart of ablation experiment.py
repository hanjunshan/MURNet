# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 00:44:53 2025

@author: y
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ====================== 1. 读取 CSV 文件 ======================
# 请将此处替换为你实际的 CSV 文件路径
csv_path = "F:\\PFAS-KANO\\结果\\消融实验绘图.csv"  
df = pd.read_csv(csv_path, encoding='gbk')


# 提取模型名称（即比较对象）和要展示的指标名称
models = df["模型"].values  
metrics = ["AUC", "ACC", "F1", "recall", "precision"]  # 指标名称，会作为横轴标签
num_models = len(models)
num_metrics = len(metrics)

# ====================== 2. 配置绘图参数 ======================
bar_width = 0.12  # 每个柱状图的宽度，可根据需要微调
# 为 6 个模型分别设置颜色，可根据喜好调整
colors = ["#C9E8DD", "#84BDBB", "#FFD199", "#FBB3AF", "#B67EC1", "#8282BC"]  
plt.figure(figsize=(12, 8))  # 设置画布大小，可根据需要调整
# 用于确定每个指标在横轴上的基础位置
x = np.arange(num_metrics)  

# ====================== 3. 绘制分组柱状图（带误差线） ======================
for i in range(num_models):
    # 计算每个模型对应柱状图在横轴上的偏移量，实现分组显示
    offset = i * bar_width  
    for j, metric in enumerate(metrics):
        mean_value = df.iloc[i][metric]  # 获取该模型该指标的均值
        std_value = df.iloc[i][f"{metric}_std"]  # 获取该模型该指标的标准差（误差值）
        
        # 绘制柱状图，yerr 用于设置误差线，capsize 设置误差线顶端横线长度
        plt.bar(
            x[j] + offset,  # 确定柱状图在横轴上的位置
            mean_value,  # 柱状图的高度，即指标均值
            width=bar_width,
            yerr=std_value,  # 添加误差线
            capsize=4,  # 误差线顶端横线的长度，让误差线更美观
            color=colors[i],  # 设置柱状图颜色
            alpha=0.8,  # 设置透明度，避免颜色过深
            # 仅在第一个指标时显示图例，避免重复显示
            label=models[i] if j == 0 else ""  
        )

# ====================== 4. 美化图表 ======================
# 设置横轴刻度和标签，让标签对应到每个指标组的中间位置
plt.xticks(x + bar_width * (num_models - 1) / 2, metrics, fontname="Arial", fontsize=16)  
plt.xlabel("Metrics", fontsize=18,fontname="Arial")  # 设置横轴标签及字体样式

# 设置纵轴范围，可根据数据实际情况调整，这里设置为从 0.4 到 1.0 展示更清晰
plt.ylim(0.2, 1.0)  
plt.yticks(fontsize=16)
plt.ylabel("Values", fontsize=18,fontname="Arial")  # 设置纵轴标签及字体样式

# 设置图表标题及字体样式
plt.title("Performance of Different Representation Combination", fontsize=18, fontname="Arial") 
# 将图例放在图表右上角外部，避免遮挡图表内容，fontsize 可调整图例字体大小
#plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left', fontsize=16)  

handles, labels = plt.gca().get_legend_handles_labels()
# 拆分图例为两行（6个模型 → 3个/行）
n_cols = 3  # 每行显示 3 个模型
plt.legend(
    handles, labels,
    ncol=n_cols,  # 列数=3 → 两行显示
    loc='upper center',  # 定位在顶部中央
    bbox_to_anchor=(0.5, -0.1),  # 调整位置到图表正下方
    fontsize=16,
    frameon=False,  # 去除边框
    columnspacing=1.5,  # 列间距
    handletextpad=0.5  # 图例符号与文本间距
)



# 自动优化图表布局，避免标签、图例等相互挤压
plt.tight_layout()  

# ====================== 5. 保存或显示图表 ======================
# 如果需要保存为图片文件，可取消下面这行注释，并设置合适的文件名和分辨率
plt.savefig("F:\\PFAS-KANO\\结果\\消融实验图.png", dpi=600, bbox_inches="tight")  
plt.show()  # 显示图表