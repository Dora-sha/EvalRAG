<template>

    <div class="left-main">
        <div class="compare-view">
            <compare-view />
        </div>
        <div class="table-view">
            <table-view />
        </div>
    </div>

</template>

<script>


import * as d3 from "d3";
import { mapState } from "vuex";
import api from "@/api/data";
import CompareView from "@/views/MainView/LeftMainView/CompareView";
import TableView from "@/views/MainView/LeftMainView/TableView"


export default {
    name: "LeftMainView",
    components: {
        CompareView, TableView

    },
    data() {
        return {
        };
    },

};


</script>


<style scoped lang="scss">
.left-main {
    width: 100%;
    height: 100%;
    box-sizing: border-box;
    // padding: 0px 1px 5px 10px;
}

.compare-view {
    width: 100%;
    height: 600px;
    background-color: antiquewhite;
}

.table-view {
    width: 100%;
    height: calc(100% - 605px);
    margin-top: 5px;
    background-color: aquamarine
}
</style>