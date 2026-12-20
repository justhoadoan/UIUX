@echo off
setlocal
cd /d "%~dp0"
if not defined ANDROID_HOME if exist "D:\CodexRuntimes\socho-android\sdk\build-tools\35.0.0" (
    set "ANDROID_HOME=D:\CodexRuntimes\socho-android\sdk"
    set "ANDROID_USER_HOME=D:\CodexRuntimes\socho-android\user"
)
if not defined ANDROID_HOME (
    echo Set ANDROID_HOME to your Android SDK directory.
    exit /b 1
)
if not defined ANDROID_USER_HOME set "ANDROID_USER_HOME=%USERPROFILE%\.android"
python -X utf8 base\package_app.py "%ANDROID_HOME%" "%ANDROID_USER_HOME%\debug.keystore" "build\outputs"
if errorlevel 1 exit /b 1
echo APK and HTML are ready in "%~dp0build\outputs"
