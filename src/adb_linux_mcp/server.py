"""ADB Linux MCP

通过ADB协议访问Linux开发板的MCP服务器。
提供run_command、upload_file、download_file、get_logs四个工具。
"""

import subprocess
from typing import Literal

from fastmcp import FastMCP

mcp = FastMCP("adb-linux")


def _run_adb(args: list[str], timeout: int = 60) -> tuple[str, str, int]:
    """运行adb命令并返回结果。

    Args:
        args: adb命令参数列表
        timeout: 超时时间（秒）

    Returns:
        (stdout, stderr, return_code) 元组
    """
    cmd = ["adb"] + args
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    return result.stdout, result.stderr, result.returncode


@mcp.tool()
def run_command(command: str, timeout: int = 60) -> dict:
    """在开发板上执行shell命令。

    Args:
        command: 要执行的shell命令
        timeout: 命令超时时间（秒），默认60秒

    Returns:
        包含stdout、stderr和return_code的字典
    """
    stdout, stderr, return_code = _run_adb(["shell", command], timeout)
    return {
        "stdout": stdout,
        "stderr": stderr,
        "return_code": return_code,
        "success": return_code == 0,
    }


@mcp.tool()
def upload_file(local_path: str, remote_path: str) -> dict:
    """上传本地文件到开发板。

    Args:
        local_path: 本地文件路径
        remote_path: 开发板上的目标路径

    Returns:
        包含success和message的字典
    """
    stdout, stderr, return_code = _run_adb(["push", local_path, remote_path])
    return {
        "success": return_code == 0,
        "message": stdout if return_code == 0 else stderr,
    }


@mcp.tool()
def download_file(remote_path: str, local_path: str) -> dict:
    """从开发板下载文件到本地。

    Args:
        remote_path: 开发板上的文件路径
        local_path: 本地保存路径

    Returns:
        包含success和message的字典
    """
    stdout, stderr, return_code = _run_adb(["pull", remote_path, local_path])
    return {
        "success": return_code == 0,
        "message": stdout if return_code == 0 else stderr,
    }


@mcp.tool()
def get_logs(
    log_type: Literal["dmesg", "syslog"] = "dmesg",
    lines: int = 100
) -> dict:
    """获取开发板的系统日志。

    Args:
        log_type: 日志类型，可选 "dmesg" 或 "syslog"
        lines: 返回的日志行数，默认100行

    Returns:
        包含logs的字典
    """
    if log_type == "dmesg":
        stdout, stderr, return_code = _run_adb(["shell", f"dmesg | tail -n {lines}"])
    elif log_type == "syslog":
        # Linux系统日志，尝试多种常见路径
        stdout, stderr, return_code = _run_adb(
            ["shell", f"cat /var/log/messages 2>/dev/null | tail -n {lines} || journalctl -n {lines} 2>/dev/null || dmesg | tail -n {lines}"]
        )
    else:
        return {"logs": "", "error": f"Unknown log_type: {log_type}"}

    return {
        "logs": stdout if return_code == 0 else stderr,
        "success": return_code == 0,
    }


def main():
    """MCP服务器入口点"""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
