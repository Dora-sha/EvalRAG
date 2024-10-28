import Vue from "vue";
import Vuex from "vuex";

import api from "@/api/data";
import * as d3 from "d3";

Vue.use(Vuex);

const store = new Vuex.Store({
    state: {
        dataSetName: "",
        fileName: "",
        selectedTab: "",
        dataNodeLink: {},
        dataTree: {}
    },
    mutations: {
        setFileName(state, payload) {
            state.fileName = payload;
        },
        setDataSetName(state, payload){
            state.dataSetName = payload;
        },

    }
});

export default store;