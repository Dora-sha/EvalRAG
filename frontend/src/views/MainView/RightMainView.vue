<template>

    <div class="right-main">
        <div class="result-ir"></div>
        <div class="result-generate"></div>

    </div>

</template>

<script>


import * as d3 from "d3";
import { mapState } from "vuex";
import api from "@/api/data";


export default {
    name: "RightMainView",
    components: {

    },
    data() {
        return {
        };
    },

};


</script>


<style scoped lang="scss">
.right-main {
    width: 100%;
    height: 100%;
    box-sizing: border-box;
    overflow: hidden;
    // padding: 0px 1px 5px 10px;
}
</style>