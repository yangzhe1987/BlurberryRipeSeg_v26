#coding:utf-8

# 图片及视频检测结果保存路径
save_path = 'save_data'

# 使用的模型路径
model_path = 'models/best.pt'
# 类别名称
names = {0: 'immature', 1: 'mature', 2: 'overmature', 3: 'semi-mature'}
# 类别中文名
CH_names = ['未成熟','成熟','过熟','半成熟']

# 检测结果存储的csv文件位置
csv_path = 'save_data/detect_result_data.csv'