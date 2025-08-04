#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Google Docs API を使用して新しいドキュメントを作成し、テキストを挿入するプログラム
初心者向けの詳細なコメント付き
"""

import os
import json
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import pickle

# Google Docs APIで使用する権限（スコープ）を定義
# ドキュメントの読み書きができる権限
SCOPES = ['https://www.googleapis.com/auth/documents']

# 認証情報ファイルのパス
CREDENTIALS_FILE = 'credentials.json'
TOKEN_FILE = 'token.pickle'

def authenticate_google_api():
    """
    Google APIへの認証を行う関数
    
    認証とは：
    - あなたがGoogleアカウントの所有者であることを証明する手続き
    - プログラムがあなたのGoogleドキュメントにアクセスする許可を得ること
    
    戻り値：
    - 認証が成功した場合：認証情報オブジェクト
    - 失敗した場合：None
    """
    creds = None
    
    # 1. 既存のトークンファイルがあるかチェック
    # トークンとは：一度認証した後、再認証を避けるために保存される認証情報
    if os.path.exists(TOKEN_FILE):
        print("既存の認証情報を読み込み中...")
        with open(TOKEN_FILE, 'rb') as token:
            creds = pickle.load(token)
    
    # 2. 有効な認証情報がない場合、または期限切れの場合
    if not creds or not creds.valid:
        # 期限切れの場合は更新を試行
        if creds and creds.expired and creds.refresh_token:
            print("認証情報を更新中...")
            creds.refresh(Request())
        else:
            # 新しい認証フローを開始
            if not os.path.exists(CREDENTIALS_FILE):
                print(f"エラー: {CREDENTIALS_FILE} が見つかりません。")
                print("Google Cloud Consoleから認証情報をダウンロードしてください。")
                return None
            
            print("Googleアカウントでの認証を開始します...")
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        
        # 認証情報をファイルに保存（次回の実行時に使用）
        with open(TOKEN_FILE, 'wb') as token:
            pickle.dump(creds, token)
        print("認証情報を保存しました。")
    
    return creds

def create_new_document(service, title="新しいドキュメント"):
    """
    新しいGoogleドキュメントを作成する関数
    
    引数：
    - service: Google Docs APIのサービスオブジェクト
    - title: ドキュメントのタイトル
    
    戻り値：
    - 成功時：作成されたドキュメントのID
    - 失敗時：None
    """
    try:
        # ドキュメントの基本情報を定義
        document = {
            'title': title
        }
        
        print(f"ドキュメント '{title}' を作成中...")
        
        # Google Docs APIを使用してドキュメントを作成
        # documents().create() は新しいドキュメントを作成するAPI呼び出し
        document = service.documents().create(body=document).execute()
        
        # 作成されたドキュメントのIDを取得
        document_id = document.get('documentId')
        print(f"ドキュメントが正常に作成されました！")
        print(f"ドキュメントID: {document_id}")
        print(f"ドキュメントURL: https://docs.google.com/document/d/{document_id}")
        
        return document_id
        
    except HttpError as error:
        print(f"ドキュメント作成中にエラーが発生しました: {error}")
        return None

def insert_text_to_document(service, document_id, text):
    """
    ドキュメントにテキストを挿入する関数
    
    引数：
    - service: Google Docs APIのサービスオブジェクト
    - document_id: テキストを挿入するドキュメントのID
    - text: 挿入するテキスト
    
    戻り値：
    - 成功時：True
    - 失敗時：False
    """
    try:
        print(f"ドキュメントにテキストを挿入中...")
        
        # テキスト挿入のためのリクエストを構築
        # requests は、ドキュメントに対して行う操作のリスト
        requests = [
            {
                'insertText': {
                    # location はテキストを挿入する位置
                    # index: 1 は、ドキュメントの最初（タイトルの後）に挿入することを意味
                    'location': {
                        'index': 1
                    },
                    'text': text
                }
            }
        ]
        
        # ドキュメントを更新
        # documents().batchUpdate() は複数の操作を一度に実行するAPI呼び出し
        result = service.documents().batchUpdate(
            documentId=document_id,
            body={'requests': requests}
        ).execute()
        
        print("テキストが正常に挿入されました！")
        return True
        
    except HttpError as error:
        print(f"テキスト挿入中にエラーが発生しました: {error}")
        return False

def main():
    """
    メイン関数：プログラムの実行を管理
    """
    print("=== Google Docs API ドキュメント作成プログラム ===")
    print()
    
    # 1. Google APIへの認証
    print("ステップ1: Google APIへの認証")
    creds = authenticate_google_api()
    if not creds:
        print("認証に失敗しました。プログラムを終了します。")
        return
    
    # 2. Google Docs APIサービスの構築
    print("\nステップ2: Google Docs APIサービスの準備")
    try:
        # build() 関数でGoogle Docs APIのサービスオブジェクトを作成
        # 'docs' はGoogle Docs APIの名前、'v1' はAPIのバージョン
        service = build('docs', 'v1', credentials=creds)
        print("Google Docs APIサービスが準備されました。")
    except Exception as e:
        print(f"APIサービスの準備中にエラーが発生しました: {e}")
        return
    
    # 3. 新しいドキュメントを作成
    print("\nステップ3: 新しいドキュメントの作成")
    document_title = input("ドキュメントのタイトルを入力してください（デフォルト: 新しいドキュメント）: ").strip()
    if not document_title:
        document_title = "新しいドキュメント"
    
    document_id = create_new_document(service, document_title)
    if not document_id:
        print("ドキュメントの作成に失敗しました。プログラムを終了します。")
        return
    
    # 4. ドキュメントにテキストを挿入
    print("\nステップ4: ドキュメントへのテキスト挿入")
    text_to_insert = input("挿入するテキストを入力してください: ").strip()
    
    if text_to_insert:
        if insert_text_to_document(service, document_id, text_to_insert):
            print(f"\n✅ 完了！")
            print(f"ドキュメント '{document_title}' が作成され、テキストが挿入されました。")
            print(f"ドキュメントURL: https://docs.google.com/document/d/{document_id}")
        else:
            print("テキストの挿入に失敗しました。")
    else:
        print("テキストが入力されませんでした。ドキュメントは空の状態で作成されました。")
        print(f"ドキュメントURL: https://docs.google.com/document/d/{document_id}")

if __name__ == '__main__':
    main() 