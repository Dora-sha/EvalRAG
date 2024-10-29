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

class DataService():
    def __init__(self):
        pass

    def get_dataset_names(self):
        dataset_options = [d for d in os.listdir(DATA_PATH) if os.path.isdir(os.path.join(DATA_PATH, d))]
        return dataset_options
    
    def get_table_view_content(self, dataset_name):
        # 遍历对应文件夹下的所有 csv 文件
        dataset_path = os.path.join(DATA_PATH, dataset_name)

        file_content_dict = {}  # 返回各个文件的内容
        file_list = []  # 返回该数据集下的所有文件

        for file in os.listdir(dataset_path):
            if file.endswith(".csv"):
                file_path = os.path.join(dataset_path, file)
                df = pd.read_csv(file_path)
                file_list.append(file)

            file_data = []
            for _, row in df.iterrows():
                # 检查 file 是否在字典中，如果不存在则初始化
                if file not in file_content_dict:
                    file_content_dict[file] = []
                file_content_dict[file].append(row.to_dict())   # 这一步直接以字典的形式进行存储，键值就是表头

        return file_list, file_content_dict

    def get_query_info(self, dataset_name, file_name, row_index):

        if dataset_name == "single-topic-rag":
            file_path = os.path.join(DATA_PATH, dataset_name, file_name)
            document_path = os.path.join(DATA_PATH, dataset_name, "documents.csv")
            df = pd.read_csv(file_path)
            
            # 检查是否有'document_index'列
            if 'document_index' not in df.columns:
                raise ValueError("'document_index'列不存在于CSV文件中")
            else:
                document_index = df.loc[row_index, 'document_index']
                query = df.loc[row_index, 'question']
                answer = df.loc[row_index, 'answer']               
                document_df = pd.read_csv(document_path)
                document_row = document_df[document_df['index'] == document_index]
                document = document_row['text'].values[0]

            query_info_dict = {
                "text": document,
                "query": query,
                "answer": answer
            }
        
        return query_info_dict











