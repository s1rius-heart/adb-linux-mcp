# ADB Linux MCP

用于通过ADB协议访问Linux开发板的MCP服务器，使Claude Code能够自主管理嵌入式设备。

适用于任何通过ADB连接的Linux设备，包括Buildroot、Debian、Ubuntu等发行版的开发板。

## 功能

- **run_command**: 在开发板上执行shell命令
- **upload_file**: 上传文件到开发板
- **download_file**: 从开发板下载文件
- **get_logs**: 获取系统日志（dmesg/syslog）

## 安装

### 前提条件

- Python 3.10+
- 系统已安装ADB工具（`adb`命令可用）
- 开发板已通过ADB连接（`adb devices`可看到设备）

### 安装MCP服务器

```bash
pip install -e .
```

## 配置

在目标项目根目录下创建 `.mcp.json`：

```json
{
  "mcpServers": {
    "adb-linux": {
      "command": "python",
      "args": ["-m", "adb_linux_mcp"],
      "env": {}
    }
  }
}
```

如果使用虚拟环境，需要指定完整Python路径：

```json
{
  "mcpServers": {
    "adb-linux": {
      "command": "/path/to/venv/bin/python",
      "args": ["-m", "adb_linux_mcp"],
      "env": {}
    }
  }
}
```

也可以直接复制示例文件：

```bash
cp mcp.json.example /your/project/.mcp.json
```

### 验证ADB连接

确保开发板已连接：

```bash
adb devices
```

输出示例：
```
List of devices attached
192.168.1.100:5555    device
```

## 使用示例

### 运行命令

```
在开发板上执行 `uname -a` 并查看输出
```

### 上传文件

```
将本地文件 ./config.txt 上传到开发板的 /etc/myapp/config.txt
```

### 下载文件

```
从开发板下载 /var/log/syslog 到本地的 ./logs/device-syslog.txt
```

### 获取日志

```
获取开发板的dmesg日志，查看最新50行
```

## 故障排除

### 设备未找到

```bash
adb devices
```

如果没有显示设备，请检查：
- USB连接是否正常
- ADB调试是否已启用
- 是否有权限问题（尝试 `adb root`）

### 权限不足

某些命令需要root权限：

```bash
adb root
```

### 路径不存在

上传文件前确保目标目录存在：

```
在开发板上创建目录 /etc/myapp
```

## 项目结构

```
adb-linux-mcp/
├── pyproject.toml
├── mcp.json.example
├── README.md
└── src/
    └── adb_linux_mcp/
        ├── __init__.py
        ├── __main__.py
        └── server.py
```

## 许可证

MIT