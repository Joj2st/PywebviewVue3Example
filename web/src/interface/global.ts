// frontend/src/types/global.d.ts

export {}; // 确保这是一个模块

declare global {
  interface Window {
    pywebview?: {
      api: {
        hello: (name: string) => Promise<void>;

        // 添加其他你需要的API方法
      };
    };
  }
}