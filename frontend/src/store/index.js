import Vue from "vue";
import Vuex from "vuex";

import api from "@/api/data";
import * as d3 from "d3";

Vue.use(Vuex);

const store = new Vuex.Store({
    state: {
        dataSetName: "",
        selectedQuery: {
            "fileName": "",
            "rowIndex": -1
        },
        selectedQueryInfo: {
            "query": "",
            "text": "",
            "answer": ""
        }

    },
    mutations: {
        setDataSetName(state, payload){
            state.dataSetName = payload;
        },
        setSelectedQuery(state, payload){
            state.selectedQuery = payload;
        },
        setSelectedQueryInfo(state, payload){
            state.selectedQueryInfo = payload;
        },

    }
});

export default store;