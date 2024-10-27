import csv
import datetime
import math
import os
import re
import json
import umap
import pickle
from tqdm import tqdm
import warnings
import numpy as np
import pandas as pd
from flask_caching import Cache
from collections import Counter
from statsmodels.tools.sm_exceptions import InterpolationWarning

from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import time


from flask import Flask, jsonify

warnings.simplefilter('ignore', InterpolationWarning)

cache = Cache()

FILE_ABS_PATH = os.path.dirname(__file__)
ROOT_PATH = os.path.abspath(os.path.join(FILE_ABS_PATH, '..'))
DATA_PATH = os.path.join(ROOT_PATH, 'data')
EMBEDDING_DATA_PATH = os.path.join(ROOT_PATH,'index','embeddingVector')
INDEXS_PATH = os.path.join(ROOT_PATH,'index','indexes')

# data using now
df, df_name = None, ''
df_dict = {}

class DataService():
    def __init__(self):
        pass

    def get_data_names(self):
        dataset_options = []
        for key in DataSetType:
            group = {"label": key, "options": []}
            for value in DataSetType[key]:
                size = DataSetInfo[value][0]
                formatted_value = f"{value:<20} {size:>10}"
                item = {"value": value}
                group["options"].append(item)
            dataset_options.append(group)
        return dataset_options

    def get_model_names(self, data_name):
        model_options = []
        data_type = DataSetInfo[data_name][1]
        group = {"label": data_type,"options": []}
        for value in EmbeddingModelType[data_type]:
            item = {"value": value}
            group["options"].append(item)
        model_options.append(group)
        return model_options
    
    def load_fvecs(self, file_path):
        with open(file_path,"rb") as f:
            data = f.read()

        file_len = len(data)

        # dim = int(np.frombuffer(data[:4],dtype=np.int32[0]))
        dim = np.frombuffer(data[:4], dtype=np.int32)[0]

        n = file_len // (4*(dim + 1))

        vectors = np.empty((n,dim),dtype=np.float32)
        offset = 0
        for i in range(n):
            offset += 4
            vectors[i] = np.frombuffer(data[offset:offset+4*dim],dtype=np.float32)
            offset += 4*dim
        return n, dim, vectors
    
    def build_graph(self, build_set):
        """
        建图所需要的一些参数：
        1. 索引的类型 index_type
        2. 高维数据 
        3. 距离的测试指标 =metric
        4.R 是什么
        5. L 是什么
        """
        # 首先，先判断下符合该设置条件的 index 是否存在
        # 构造路径

        dataset_name = build_set['dataset_name']
        model_name = build_set['model_name']
        index_type = build_set['index_type']
        metric = build_set['metric']
        r = build_set['r']
        l = build_set['l']
        index_path = dataset_name + "_" + model_name + "_"  + metric + "_" + str(r) + "_" + str(l) + "." + index_type
            # 检查文件是否存在
        if os.path.exists(index_path):
            print(f"The file '{index_path}' exists.")
            # 这里直接使用 load 的方法进行
        else:
            print(f"The file '{index_path}' does not exist.")
            # 开始建图
            # 首先先读数据
            data_path = os.path.join(ROOT_PATH, "index", "embeddingVector", dataset_name + "_" + model_name + ".fvecs")
            n, dim, data = self.load_fvecs(data_path)
            # index = glass.Index(index_type = index_type, dim = dim, metric = metric,R = r,L = l)
            # graph = index.build(data)
        return data






