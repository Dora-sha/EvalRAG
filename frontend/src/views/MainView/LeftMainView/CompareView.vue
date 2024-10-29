<template>

    <div class="compare-main">
        <div class="setting-main">
            <div class="text-class">RAG Component Setting</div>
            <div class="chunk-class">
                <Selector :placeholder1="'chunk'" :placeholder2="'please choose'" :options1="categoryOptions"
                    :options2="itemOptions" :value1="selectedCategory" :isFilterable="true"
                    @selectorChanged="handleSelectorChange" />

            </div>
            <div class="embed-class">
                <Selector :placeholder1="'embed'" :placeholder2="'please choose'" :options1="categoryOptions"
                    :options2="itemOptions" :value1="selectedCategory" :isFilterable="true"
                    @selectorChanged="handleSelectorChange" />
            </div>
            <div class="chatllm-class">
                <Selector :placeholder1="'chatllm'" :placeholder2="'please choose'" :options1="categoryOptions"
                    :options2="itemOptions" :value1="selectedCategory" :isFilterable="true"
                    @selectorChanged="handleSelectorChange" />

            </div>


        </div>

        <div class="text-show-main">
            {{this.$store.state.selectedQueryInfo}}



        </div>
    </div>

</template>

<script>

import * as d3 from "d3";
import { mapState } from "vuex";
import api from "@/api/data";
import Selector from '@/components/Selector.vue';  // 根据组件的实际路径引入

export default {
    name: "CompareView",
    components: {
        Selector

    },
    data() {
        return {
        };
    },
    methods: {
        async getSelectedQueryPage() {
            let file = this.$store.state.selectedQuery["fileName"];
            let rowIndex = this.$store.state.selectedQuery["rowIndex"]
            let dataSetName = this.$store.state.dataSetName
            const response = await api.getSelectedQuery({ "dataSetName": dataSetName, "fileName": file, "rowIndex": rowIndex })
            this.$store.commit("setSelectedQueryInfo", response["data"])
        }

    },
    computed: {
        ...mapState({
            selectedQuery: "selectedQuery"

        })


    },
    watch: {
        selectedQuery(oldVal, newVal) {
            if (oldVal !== newVal) {
                console.log("是否被触发!!!")
                this.getSelectedQueryPage()
            }


        }
    }

};

</script>

<style scoped lang="scss">
.compare-main {
    display: flex;
    flex-direction: row;
    width: 100%;
    height: 100%;
    box-sizing: border-box;
    gap: 3px;
    // padding: 0px 1px 5px 10px;
}

.setting-main {
    flex: 2;
    height: 100%;
    background-color: white;
}

.text-show-main {
    flex: 8;
    height: 100%;
    background-color: white;
}

.text-class {
    // font-weight: bold;  /* 加粗 */
    // text-align: center;  /* 水平居中 */
    font-size: 16px;
    /* 字体大小 */
    padding: 10px;
    /* 内边距 */
    color: #333;
    /* 文字颜色 */
}

.chunk-class {
    height: 40px;
    box-sizing: border-box;
    padding: 10px 10px 10px 10px;
    /* 修正 padding 语法 */
}


.embed-class {
    height: 40px;
    box-sizing: border-box;
    padding: 10px 10px 10px 10px;
    /* 修正 padding 语法 */
}

.chatllm-class {
    height: 40px;
    box-sizing: border-box;
    padding: 10px 10px 10px 10px;
    /* 修正 padding 语法 */
}
</style>