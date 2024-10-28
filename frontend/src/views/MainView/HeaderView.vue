<template>

    <div class="header-main">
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
        };
    },

};

</script>

<style scoped lang="scss">
.header-main {
    width: 100%;
    height: 100%;
    box-sizing: border-box;
    padding: 0px 1px 5px 10px;
}
</style>