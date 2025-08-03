#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
上傳到 GitHub 腳本
將專案上傳到 https://github.com/JOVIANpega/Merge_video_from_github
"""

import os
import subprocess
import sys

def run_command(cmd, description=""):
    """執行命令並顯示結果"""
    if description:
        print(f"🔄 {description}...")
    
    print(f"📝 執行: {cmd}")
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding='utf-8')
        
        if result.stdout:
            print(f"✅ 輸出: {result.stdout.strip()}")
        
        if result.stderr and result.returncode != 0:
            print(f"❌ 錯誤: {result.stderr.strip()}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ 執行失敗: {e}")
        return False

def check_git():
    """檢查 Git 是否已安裝"""
    print("🔍 檢查 Git...")
    return run_command("git --version", "檢查 Git 版本")

def init_git_repo():
    """初始化 Git 倉庫"""
    if not os.path.exists(".git"):
        print("📁 初始化 Git 倉庫...")
        return run_command("git init", "初始化 Git")
    else:
        print("✅ Git 倉庫已存在")
        return True

def add_remote():
    """添加遠程倉庫"""
    print("🔗 設置遠程倉庫...")
    
    # 檢查是否已有 origin
    result = subprocess.run("git remote -v", shell=True, capture_output=True, text=True)
    
    if "origin" in result.stdout:
        print("✅ 遠程倉庫已設置")
        return True
    else:
        repo_url = "https://github.com/JOVIANpega/Merge_video_from_github.git"
        return run_command(f"git remote add origin {repo_url}", "添加遠程倉庫")

def create_gitignore():
    """確保 .gitignore 存在"""
    if not os.path.exists(".gitignore"):
        print("⚠️ .gitignore 不存在，請先創建")
        return False
    else:
        print("✅ .gitignore 已存在")
        return True

def stage_files():
    """暫存檔案"""
    print("📦 暫存檔案...")
    
    # 添加所有檔案
    if not run_command("git add .", "添加所有檔案"):
        return False
    
    # 檢查暫存狀態
    return run_command("git status", "檢查暫存狀態")

def commit_changes():
    """提交變更"""
    print("💾 提交變更...")
    
    commit_message = 'V1.0 "vierge mideo" - 初始發布\n\n✨ 新功能:\n- 整合 MP4-Merge 和 VidMerger 工具\n- 完整中文檔名支援\n- 自動檔名生成\n- EXE 獨立執行版本\n- 圖形化使用者介面'
    
    return run_command(f'git commit -m "{commit_message}"', "提交變更")

def push_to_github():
    """推送到 GitHub"""
    print("🚀 推送到 GitHub...")
    
    # 設置分支並推送
    if not run_command("git branch -M main", "設置主分支"):
        return False
    
    return run_command("git push -u origin main", "推送到 GitHub")

def create_tag():
    """創建版本標籤"""
    print("🏷️ 創建版本標籤...")
    
    tag_name = "v1.0"
    tag_message = 'V1.0 "vierge mideo" - 初始發布'
    
    if not run_command(f'git tag -a {tag_name} -m "{tag_message}"', "創建標籤"):
        return False
    
    return run_command(f"git push origin {tag_name}", "推送標籤")

def main():
    """主函數"""
    print("🎬 Merge Video from GitHub - 上傳腳本")
    print("=" * 50)
    print("📍 目標倉庫: https://github.com/JOVIANpega/Merge_video_from_github")
    print("🏷️ 版本: V1.0 \"vierge mideo\"")
    print()
    
    # 檢查先決條件
    if not check_git():
        print("❌ Git 未安裝或無法使用")
        return
    
    if not create_gitignore():
        print("❌ .gitignore 檔案問題")
        return
    
    # Git 操作流程
    steps = [
        ("初始化 Git 倉庫", init_git_repo),
        ("添加遠程倉庫", add_remote),
        ("暫存檔案", stage_files),
        ("提交變更", commit_changes),
        ("推送到 GitHub", push_to_github),
        ("創建版本標籤", create_tag),
    ]
    
    for step_name, step_func in steps:
        print(f"\n🔄 {step_name}...")
        if not step_func():
            print(f"❌ {step_name} 失敗")
            print("\n💡 可能的解決方案:")
            print("1. 檢查網路連線")
            print("2. 確認 GitHub 倉庫存在且有權限")
            print("3. 檢查 Git 配置 (git config --global user.name/user.email)")
            return
        print(f"✅ {step_name} 完成")
    
    print("\n" + "=" * 50)
    print("🎉 上傳完成！")
    print("📍 GitHub 倉庫: https://github.com/JOVIANpega/Merge_video_from_github")
    print("🏷️ 版本標籤: v1.0")
    print("\n💡 接下來您可以:")
    print("1. 在 GitHub 上查看專案")
    print("2. 編輯 Release 說明")
    print("3. 分享給其他用戶")

if __name__ == "__main__":
    main()
