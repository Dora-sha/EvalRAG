<template>

    <div class="header-main">
        <el-select v-model="selectedDataSet" clearable placeholder="Please select one dataset" class="selector-class">
            <el-option v-for="item in this.dataSetOptions" :key="item" :label="item" :value="item">
            </el-option>
        </el-select>
    </div>

</template>

<script>

import * as d3 from "d3";
import { mapState } from "vuex";
import api from "@/api/data";


export default {
    name: "HeaderView",
    components: {

    },
    data() {
        return {
            options: [1,2,3,4],
            selectedDataSet: '',
            dataSetOptions: [],
        };
    },
    mounted() {
        this.getDataSetNames()
    },
    methods: {
        async getDataSetNames(){
            const response = await api.getDataNames()
            console.log("对这个进行输出",response)
            this.dataSetOptions = response["data"]["dataSetOptions"]
            
        }
    },
    computed: {
        ...mapState({
            dataSetName: "dataSetName"
        })
    },
    watch: {
        selectedDataSet(newVal) {
            this.$store.commit("setDataSetName", newVal)
        }
    }

};

</script>

<style scoped lang="scss">
.header-main {
    display: flex;
    width: 100%;
    height: 100%;
    box-sizing: border-box;
    align-items: center;
    padding: 0px 0px 0px 20px;
}

.selector-class{
    box-sizing: border-box;
}
</style>