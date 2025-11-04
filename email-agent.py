# main.py - 你的主程序
import os
import subprocess
import json
from dotenv import load_dotenv
import google.generativeai as genai

# 加载环境变量
load_dotenv()

# 配置Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    print("❌ 请设置 GEMINI_API_KEY 环境变量")
    exit(1)

genai.configure(api_key=GEMINI_API_KEY)

def classify_email(content):
    """使用Gemini对邮件内容进行分类"""
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        prompt = f"""请将以下邮件内容分类为【工作】、【个人】、【推广】或【其他】。
只需返回单个类别名称，不要返回其他任何文字。

邮件内容：{content[:500]}"""
        
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"分类失败: {e}"

def get_messages_via_subprocess():
    """通过子进程获取邮件，避免警告污染输出"""
    try:
        # 运行认证子进程
        result = subprocess.run(
            [sys.executable, 'gmail_auth.py'],
            capture_output=True, 
            text=True,
            timeout=30
        )
        
        if "成功" in result.stdout:
            # 如果认证成功，在主进程中使用服务
            from gmail_auth import get_gmail_service
            service = get_gmail_service()
            
            # 获取邮件
            results = service.users().messages().list(userId='me', maxResults=5).execute()
            return results.get('messages', [])
        else:
            print("❌ 认证失败")
            return []
            
    except Exception as e:
        print(f"❌ 子进程错误: {e}")
        return []

def main():
    print("🚀 我的智能邮件助手启动成功！")
    
    try:
        # 直接导入（警告只会出现一次在开头）
        from gmail_auth import get_gmail_service
        service = get_gmail_service()
        
        # 获取最近5封邮件
        results = service.users().messages().list(userId='me', maxResults=5).execute()
        messages = results.get('messages', [])
        
        if not messages:
            print('没有找到邮件。')
        else:
            print('邮件分类结果:')
            print('=' * 50)
            
            for i, message in enumerate(messages):
                msg = service.users().messages().get(
                    userId='me', 
                    id=message['id'], 
                    format='metadata'
                ).execute()
                headers = msg['payload']['headers']
                
                # 提取发件人和主题
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), '无主题')
                sender = next((h['value'] for h in headers if h['name'] == 'From'), '未知发件人')
                
                print(f"{i+1}. 📧 发件人: {sender}")
                print(f"    📝 主题: {subject}")
                
                # 使用AI分类
                category = classify_email(msg['snippet'])
                print(f"    🏷️  分类: {category}")
                print(f"    📄 片段: {msg['snippet'][:80]}...")
                print("-" * 50)
                    
    except Exception as error:
        print(f"❌ 发生错误: {error}")

if __name__ == "__main__":
    import sys
    # 如果在Windows上，需要不同的处理
    if os.name == 'nt':
        os.environ['GRPC_VERBOSITY'] = 'ERROR'
    
    main()