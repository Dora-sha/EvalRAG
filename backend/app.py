import os
import json
from flask_cors import CORS
from flask import Flask, request, jsonify
import numpy as np
import pandas as pd

from alg.dataService import DataService

app = Flask(__name__)

CORS(app)

UPLOAD_FOLDER = './static/images'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'JPEG'}

FILE_ABS_PATH = os.path.dirname(__file__)
ROOT_PATH = os.path.abspath(os.path.join(FILE_ABS_PATH, '..'))
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


def allowed_file(filename):
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


dm = DataService()

def convert(obj):
    if isinstance(obj, np.float32):
        return float(obj)
    elif isinstance(obj, np.int32):
        return int(obj)
    elif isinstance(obj, dict):
        return {k: convert(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convert(i) for i in obj]
    return obj

@app.route('/get_dataset_names', methods=['POST'])
def get_dataset_names():
    dataset_names = dm.get_dataset_names()
    return {"dataSetOptions": dataset_names}

@app.route('/get_table_content', methods=['POST'])
def get_table_view_content():
    data = request.json
    table_list, table_content = dm.get_table_view_content(dataset_name = data["dataSetName"])
    return {"tableName": table_list,"tableContent": table_content}

@app.route('/get_query_page', methods=['POST'])
def get_query_info():
    data = request.json
    query_info_dict = dm.get_query_info(
        dataset_name=data["dataSetName"],
        file_name=data["fileName"],
        row_index=data["rowIndex"]
    )
    return query_info_dict


if __name__ == '__main__':
    # dm.load_init()
    app.run(host="0.0.0.0", port=8787, debug=True)
