<template>

    <div v-if="this.$store.state.dataSetName" class="table-main">

        <el-tabs v-model="selectedTabValue" type="card" @tab-click="handleClick">
            <el-tab-pane v-for="(file, index) in fileList" :key="index" :label="file" :name="file">

                <!-- 判断 fileContent 是否存在 -->
                <el-table v-if="fileContent && fileContent[file]"
                    :data="fileContent[file].map((item, index) => ({ ...item, rowIndex: index }))" style="width: 100%"
                    height="250" :stripe="true" :border="true" :highlight-current-row="true"
                    @row-click="(row, column, event) => handleRowClick(row, file, event)">

                    <!-- 动态生成列 -->
                    <el-table-column v-for="(value, key) in fileContent[file][0]" :key="key" :prop="key" :label="key"
                        show-overflow-tooltip fixed>
                    </el-table-column>

                </el-table>

                <div v-else>
                    数据加载中...
                </div>

            </el-tab-pane>
        </el-tabs>



    </div>

</template>

<script>

import * as d3 from "d3";
import { mapState } from "vuex";
import api from "@/api/data";


export default {
    name: "TableView",
    components: {

    },
    data() {
        return {
            selectedTabValue: "",
            fileList: [],
            fileContent: {}
        };
    },
    mounted() {

    },
    methods: {
        async getTableFiles() {
            const response = await api.getTableContent({ "dataSetName": this.$store.state.dataSetName });

            this.fileList = response["data"]["tableName"]
            this.selectedTabValue = this.fileList[0]
            this.fileContent = response["data"]["tableContent"]
        },
        handleClick(tab, event) {
            console.log(tab, event);
        },
        async handleRowClick(row, file) {
            // 从行数据中获取行索引
            const rowIndex = row.rowIndex;
            // 在这里获取我选中对应的 query 以及对应document 的内容
            this.$store.commit("setSelectedQuery", { "rowIndex": rowIndex, "fileName": file })

            // const content = await api.getSelectedQuery({"datasetName": this.$store.state.dataSetName,"rowIndex":row});
            // console.log(`Clicked file: ${file}, Row Index: ${rowIndex}`);
            console.log(this.$store.state.selectedQuery);
        },
    },
    computed: {
        ...mapState({
            dataSetName: "dataSetName"
        })
    },
    watch: {
        dataSetName(newVal, oldVal) {
            if (newVal !== oldVal) {
                this.getTableFiles()
            }
        }
    }

};

</script>

<style scoped lang="scss">
.table-main {
    width: 100%;
    height: 100%;
    margin-left: -1px;
    box-sizing: border-box;
    // padding: 0px 1px 0px 0px;
    overflow: hidden;

}
</style>

<style>
.el-tabs--card>.el-tabs__header {
    padding: 0;
    position: relative;
    margin: 0 0 0px;
    background-color: white;
}

.el-tabs__content {
    overflow: hidden;
    position: relative;
    margin-left: 1.5px;
    padding-bottom: 15px;
    background-color: white;
}
</style>