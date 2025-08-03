@echo off
REM VidMerger 包裝批次檔
REM 呼叫 Python 包裝腳本

python "%~dp0vidmerger_wrapper.py" %*
