import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  // build: {
  //     outDir: '../dist',  // 输出到项目根目录的 build 文件夹
  //     emptyOutDir: true
  // }
})
