import {defineConfig} from '@playwright/test';
export default defineConfig({testDir:'tests',testMatch:'browser.spec.mjs',workers:1,timeout:45000,
 use:{channel:'chrome',headless:true,baseURL:'http://127.0.0.1:5173',viewport:{width:1280,height:720}},
 webServer:{command:'npm run dev -- --port 5173 --strictPort',url:'http://127.0.0.1:5173',reuseExistingServer:false},
 reporter:[['list']],});
