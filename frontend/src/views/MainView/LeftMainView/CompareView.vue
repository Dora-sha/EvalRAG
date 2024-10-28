<template>

    <div class="compare-main">
    </div>

</template>

<script>

import * as d3 from "d3";
import { mapState } from "vuex";
import api from "@/api/data";


export default {
    name: "CompareView",
    components: {

    },
    data() {
        return {
        };
    },

};

</script>

<style scoped lang="scss">
.compare-main {
    width: 100%;
    height: 100%;
    box-sizing: border-box;
    // padding: 0px 1px 5px 10px;
}
</style>