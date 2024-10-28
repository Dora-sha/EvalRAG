import Vue from "vue";
import Vuex from "vuex";

// import Instance from "@/utils/Instance";
// import Node from "@/utils/Node";
// import Insight from "@/utils/Insight";

import api from "@/api/data";
import * as d3 from "d3";

Vue.use(Vuex);

const store = new Vuex.Store({
    state: {
        fileName: "",
        selectedTab: "",
        dataNodeLink: {},
        dataTree: {}
    },
    mutations: {
        setFileName(state, payload) {
            state.fileName = payload;
        },
        updateSelectedTab(state, payload) {
            state.selectedTab = payload;
        },
        setDataNodeLink(state, payload) {
            state.dataNodeLink = payload;
        },
        setDataTree(state, payload) {
            state.dataTree = payload;
        }
    }
});

export default store;