#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
環境セットアップのテストスクリプト
Google Docs APIを使用する前の準備が整っているかを確認します
"""

import sys
import os

def check_python_version():
    """Pythonのバージョンをチェック"""
    print("=== Python バージョンチェック ===")
    version = sys.version_info
    print(f"Python バージョン: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 7:
        print("✅ Python バージョンは要件を満たしています")
        return True
    else:
        print("❌ Python 3.7以上が必要です")
        return False

def check_required_packages():
    """必要なパッケージがインストールされているかをチェック"""
    print("\n=== 必要なパッケージのチェック ===")
    
    required_packages = [
        ('google-api-python-client', 'googleapiclient'),
        ('google-auth-httplib2', 'google_auth_httplib2'), 
        ('google-auth-oauthlib', 'google_auth_oauthlib')
    ]
    
    missing_packages = []
    
    for package_name, import_name in required_packages:
        try:
            __import__(import_name)
            print(f"✅ {package_name} がインストールされています")
        except ImportError:
            print(f"❌ {package_name} がインストールされていません")
            missing_packages.append(package_name)
    
    if missing_packages:
        print(f"\n以下のコマンドで不足しているパッケージをインストールしてください：")
        print(f"pip install {' '.join(missing_packages)}")
        return False
    else:
        print("✅ すべての必要なパッケージがインストールされています")
        return True

def check_credentials_file():
    """認証情報ファイルの存在をチェック"""
    print("\n=== 認証情報ファイルのチェック ===")
    
    credentials_file = 'credentials.json'
    
    if os.path.exists(credentials_file):
        print(f"✅ {credentials_file} が見つかりました")
        
        # ファイルサイズをチェック
        file_size = os.path.getsize(credentials_file)
        if file_size > 0:
            print(f"✅ ファイルサイズ: {file_size} バイト")
            return True
        else:
            print("❌ ファイルが空です")
            return False
    else:
        print(f"❌ {credentials_file} が見つかりません")
        print("Google Cloud Consoleから認証情報をダウンロードしてください")
        return False

def check_requirements_file():
    """requirements.txtファイルの存在をチェック"""
    print("\n=== requirements.txtファイルのチェック ===")
    
    if os.path.exists('requirements.txt'):
        print("✅ requirements.txt が見つかりました")
        return True
    else:
        print("❌ requirements.txt が見つかりません")
        return False

def main():
    """メイン関数"""
    print("Google Docs API 環境セットアップテスト")
    print("=" * 50)
    
    # 各チェックを実行
    python_ok = check_python_version()
    packages_ok = check_required_packages()
    credentials_ok = check_credentials_file()
    requirements_ok = check_requirements_file()
    
    # 結果のまとめ
    print("\n" + "=" * 50)
    print("=== テスト結果のまとめ ===")
    
    all_ok = python_ok and packages_ok and credentials_ok and requirements_ok
    
    if all_ok:
        print("🎉 すべてのチェックが成功しました！")
        print("Google Docs APIプログラムを実行できます。")
        print("\n次のコマンドでプログラムを実行してください：")
        print("python google_docs_creator.py")
    else:
        print("⚠️  いくつかの問題が見つかりました。")
        print("上記の指示に従って問題を解決してください。")
        
        if not python_ok:
            print("- Python 3.7以上をインストールしてください")
        if not packages_ok:
            print("- 必要なパッケージをインストールしてください")
        if not credentials_ok:
            print("- Google Cloud Consoleから認証情報をダウンロードしてください")
        if not requirements_ok:
            print("- requirements.txtファイルが存在することを確認してください")

if __name__ == '__main__':
    main() 