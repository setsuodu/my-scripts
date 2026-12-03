rem Windows文件夹递归所有子目录，文件全部移到根目录
rem Chrome 插件 Resources Downloader 专用
rem 把该批处理，放在根目录下执行

@echo off
rem 强制使用 UTF-8 编码，防止中文路径或文件名乱码
chcp 65001 >nul

echo 正在递归移动文件到当前根目录...

rem 遍历当前目录下所有子文件夹中的文件，并执行 move 命令
for /r %%i in (*) do (
    rem 确保不移动脚本自身
    if not "%%~fxi"=="%~fx0" (
        move "%%i" "%cd%\"
    )
)

echo.
echo 所有子目录文件已移动完毕！
pause
