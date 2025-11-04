# gmail_auth.py - 独立的认证模块
import os
import sys
import warnings

# 彻底禁用所有警告
warnings.filterwarnings('ignore')
os.environ['GRPC_DNS_RESOLVER'] = 'native'
os.environ['GRPC_VERBOSITY'] = 'NONE'

# 重定向stderr到/dev/null
sys.stderr = open(os.devnull, 'w')

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

def get_gmail_service():
    """获取Gmail服务对象，所有警告都在这个独立进程中处理"""
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as token:
            token.write(creds.to_json())
    
    return build("gmail", "v1", credentials=creds)

if __name__ == "__main__":
    # 测试用
    service = get_gmail_service()
    print("Gmail服务初始化成功")