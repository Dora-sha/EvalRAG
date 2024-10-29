<template>
    <div class="page-view">

        <div class="header-view">
            <header-view />

        </div>

        <div class="main-view">

            <div class="left-view">
                <left-main-view />
            </div>

            <div class="right-view">
                <right-main-view />
            </div>

        </div>


    </div>
</template>

<script>


import * as d3 from "d3";
import { mapState } from "vuex";
import api from "@/api/data";
import HeaderView from "@/views/MainView/HeaderView";
import LeftMainView from "@/views/MainView/LeftMainView";
import RightMainView from "@/views/MainView/RightMainView";


export default {
    name: "MainView",
    components: {
        HeaderView, LeftMainView, RightMainView

    },
    data() {
        return {
        };
    },

};


</script>

<style scoped lang="scss">
.page-view {
    width: 100%;
    height: 100%;
    box-sizing: border-box;
    background-color: #eaecee;
    overflow: hidden;
}

.header-view {
    width: 100%;
    height: 40px;
    background-color: white;
}

.main-view {
    width: calc(100% - 10px);
    height: calc(100% - 40px);
    margin-left: 5px;
    margin-top: 3px;
    box-sizing: border-box;
    display: flex;
    gap: 3px;
    overflow: hidden;

    .left-view {
        flex: 8;
        height: 100%;
        border-radius: 5px;
    }

    .right-view {
        flex: 2;
        height: 100%;
        border-radius: 5px;
        background-color: white;
        overflow: hidden;
    }
}
</style>