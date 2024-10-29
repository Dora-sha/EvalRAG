import request from "@/utils/request";

export default {
    getDataNames(data) {
        return request({
            url: "/get_dataset_names",
            method: "post",
            data
        });
    },
    getTableContent(data){
        return request({
            url: "/get_table_content",
            method: "post",
            data
        })
    },
    getSelectedQuery(data){
        return request({
            url: "/get_query_page",
            method: "post",
            data
        })
    }

};
