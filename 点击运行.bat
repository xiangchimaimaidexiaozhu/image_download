@echo off
chcp 65001 >nul
title 图片下载工具选择菜单

:menu
cls
echo ================================
echo        图片下载工具选择菜单
echo         作者system:error
echo ================================
echo.
echo 请选择要执行的操作：
echo.
echo [1] 重复保存同一URL的图片 (执行 first.py)
echo [2] 保存多个URL的图片 (执行 second.py)
echo [3] 退出程序
echo.
set /p choice="请输入数字选择 (1-3): "

if "%choice%"=="1" goto option1
if "%choice%"=="2" goto option2
if "%choice%"=="3" goto exit
echo.
echo 错误: 请输入有效的数字 (1-3)!
echo 按任意键继续...
pause >nul
goto menu

:option1
cls
echo ================================
echo     重复保存同一URL的图片
echo ================================
echo.
echo 将执行 first.py 脚本
echo.
pip install requests
python first.py
echo.
echo 按任意键返回主菜单...
pause >nul
goto menu

:option2
cls
echo ================================
echo       保存多个URL的图片
echo ================================
echo.
echo 将执行 second.py 脚本
echo.
pip install requests
python second.py
echo.
echo 按任意键返回主菜单...
pause >nul
goto menu

:exit
cls
echo 感谢使用图片下载工具!
timeout /t 2 >nul
exit