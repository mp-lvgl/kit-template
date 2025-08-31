
# 快速上手（4 步）

1. 安装 mpremote：`pip install mpremote`
2. 烧录固件：把你的 `firmware.bin` 放到 firmware/esp32/，用 esptool 烧录
3. 修改配置：复制 kit/config.example.json 为 kit/config.json，调整引脚参数
4. 一键部署：
   - macOS/Linux: `bash tools/deploy.sh`
   - Windows: `powershell -ExecutionPolicy Bypass -File tools/deploy.ps1`
