import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173, // 开发服务器端口 (容器内)
    host: true, // 允许外部访问
    proxy: {
      '/api': {
        // 修改这里：从 5000 改为 5001
        target: 'http://localhost:5001', 
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ''),
      },
    },
  },
})
