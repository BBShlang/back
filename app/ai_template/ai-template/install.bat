@echo off
rem Скрипт для установки зависимостей в системе Windows

echo Установка зависимостей...
pip install -r requirements.txt

if %ERRORLEVEL% EQU 0 (
    echo Установка завершена успешно!
) else (
    echo Произошла ошибка при установке зависимостей.
)

pause