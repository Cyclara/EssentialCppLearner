@echo off
chcp 65001 >nul
setlocal EnableDelayedExpansion

REM ============================================================
REM  Essential C++ 学习器 · 一键构建两个分发产物
REM    · dist\EssentialCppLearner-Portable-vX.Y.zip   （绿色便携版）
REM    · dist\EssentialCppLearner-Setup-vX.Y.exe      （安装向导版）
REM  用法：在项目根目录（c++_learning/）双击或命令行运行
REM ============================================================

set VERSION=1.1
set APP_NAME=EssentialCppLearner
set PROJECT_ROOT=%~dp0..
pushd "%PROJECT_ROOT%"

echo.
echo ========================================================
echo   Essential C++ 学习器  ·  构建 v%VERSION%
echo ========================================================

REM ---------- [1/6] 检查并准备 vendor\mingw64 ----------
echo.
echo [1/6] 检查 vendor\mingw64 ...
if exist "vendor\mingw64\bin\g++.exe" (
    echo   [OK] vendor\mingw64 已就位
) else (
    if exist "..\mingw64\bin\g++.exe" (
        echo   [*] 发现 ..\mingw64，移动到 vendor\mingw64 ...
        if not exist "vendor" mkdir "vendor"
        move /Y "..\mingw64" "vendor\mingw64" >nul
        if errorlevel 1 (
            echo   [X] 移动失败。请手动把 mingw64 文件夹放到：
            echo       %PROJECT_ROOT%\vendor\mingw64
            goto :FAIL
        )
        echo   [OK] 已移动到 vendor\mingw64
    ) else (
        echo   [X] 没找到 MinGW 编译器！
        echo.
        echo       请先把 mingw64 文件夹放到下面任一位置：
        echo         %PROJECT_ROOT%\vendor\mingw64      （推荐）
        echo         %PROJECT_ROOT%\..\mingw64          （脚本会自动搬过去）
        echo.
        echo       下载地址：https://winlibs.com/
        echo       选 x86_64 / UCRT runtime / POSIX threads / SEH 版本。
        goto :FAIL
    )
)

REM ---------- [2/6] 检查 PyInstaller ----------
echo.
echo [2/6] 检查 PyInstaller ...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo   [*] 未找到，正在安装 ...
    pip install pyinstaller
    if errorlevel 1 goto :FAIL
)
echo   [OK] PyInstaller 就绪

REM ---------- [3/6] 清理旧构建 ----------
echo.
echo [3/6] 清理旧的 build\ 和 dist\ ...
if exist "build" rmdir /s /q "build"
if exist "dist"  rmdir /s /q "dist"
echo   [OK]

REM ---------- [4/6] 运行 PyInstaller ----------
echo.
echo [4/6] 运行 PyInstaller（可能需要 1-3 分钟）...
pyinstaller --noconfirm --clean EssentialCppLearner.spec
if errorlevel 1 goto :FAIL
if not exist "dist\%APP_NAME%\%APP_NAME%.exe" (
    echo   [X] PyInstaller 完成但没看到产物 exe
    goto :FAIL
)
echo   [OK] PyInstaller 完成，产物在 dist\%APP_NAME%\

REM ---------- [5/6] 打绿色 zip ----------
echo.
echo [5/6] 压缩绿色便携版 ...
set ZIP_NAME=%APP_NAME%-Portable-v%VERSION%.zip
powershell -NoProfile -Command "Compress-Archive -Path 'dist\%APP_NAME%\*' -DestinationPath 'dist\%ZIP_NAME%' -CompressionLevel Optimal -Force"
if errorlevel 1 goto :FAIL
echo   [OK] dist\%ZIP_NAME%

REM ---------- [6/6] 调用 Inno Setup 编译安装包 ----------
echo.
echo [6/6] 编译 Inno Setup 安装包 ...
set ISCC=
for %%P in (
    "%PROJECT_ROOT%\..\Inno Setup 6\ISCC.exe"
    "C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
    "C:\Program Files\Inno Setup 6\ISCC.exe"
    "%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe"
    "%USERPROFILE%\AppData\Local\Programs\Inno Setup 6\ISCC.exe"
) do (
    if exist %%P set ISCC=%%P
)
if "!ISCC!"=="" (
    echo   [!] 没找到 Inno Setup 6 的 ISCC.exe
    echo       安装版跳过。如需安装版，请先装 Inno Setup 6：
    echo         https://jrsoftware.org/isdl.php
    echo       装好后重新运行本脚本即可。
    goto :DONE
)

"!ISCC!" /DMyAppVersion=%VERSION% "%~dp0installer.iss"
if errorlevel 1 goto :FAIL
echo   [OK] dist\%APP_NAME%-Setup-v%VERSION%.exe

:DONE
echo.
echo ========================================================
echo   构建完成 ^>_^<
echo ------------------------------------------------------
if exist "dist\%APP_NAME%-Portable-v%VERSION%.zip"  echo   绿色版:  dist\%APP_NAME%-Portable-v%VERSION%.zip
if exist "dist\%APP_NAME%-Setup-v%VERSION%.exe"     echo   安装版:  dist\%APP_NAME%-Setup-v%VERSION%.exe
echo ========================================================
popd
pause
exit /b 0

:FAIL
echo.
echo ========================================================
echo   构建失败！请看上方的错误提示
echo ========================================================
popd
pause
exit /b 1
