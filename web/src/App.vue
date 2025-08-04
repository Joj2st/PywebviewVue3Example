<template>
  <button @click="lll">点击我</button>
</template>
<script setup lang="ts">
if (window.pywebview) {
  console.log('hello pywebview')
}
const lll = async () => {
  let ms = await window.pywebview?.api.hello("pywebview")
  alert(ms)
}
</script>
<style scoped>

</style>
