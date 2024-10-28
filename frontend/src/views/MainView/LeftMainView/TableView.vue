<template>

    <div v-if="this.$store.state.dataSetName" class="table-main">

        <el-tabs v-model="selectedTabValue" type="card" @tab-click="handleClick">
            <el-tab-pane v-for="(file, index) in fileList" :key="index" :label="file" :name="file">

                <!-- 判断 fileContent 是否存在 -->
                <el-table v-if="fileContent && fileContent[file]" :data="fileContent[file]" style="width: 100%" height="250">

                    <!-- 动态生成列 -->
                    <el-table-column v-for="(value, key) in fileContent[file][0]" :key="key" :prop="key" :label="key" fixed>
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
            console.log("对这个输出看下", this.fileContent["documents.csv"])
        },
        handleClick(tab, event) {
            console.log(tab, event);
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
    box-sizing: border-box;
    padding: 0px 1px 10px 10px;
    overflow: hidden;

}
</style>