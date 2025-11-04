# 🧠 智能邮件分类助手 (AI-Powered Email Classification Assistant)

一个能够自动阅读你的Gmail邮件，并使用Google Gemini AI模型进行智能分类的Python脚本。

**🚀 项目状态：** 基础功能已完成！可成功识别并分类【工作】、【个人】、【推广】和【其他】邮件。

---

## ✨ 功能特性

- **📧 邮件读取**：通过Gmail API安全读取你的收件箱。
- **🤖 AI智能分类**：利用Gemini大模型理解邮件内容，自动分类。
- **🏷️ 清晰可视化**：在终端中清晰展示发件人、主题、分类结果和内容片段。
- **🔐 安全第一**：使用OAuth 2.0流程授权，API密钥通过环境变量管理，无泄露风险。

---

## 🛠️ 技术栈

| 组件 | 技术选择 | 用途 |
| :--- | :--- | :--- |
| **后端语言** | Python 3 | 项目核心逻辑 |
| **邮件服务** | Gmail API | 读取和访问Gmail数据 |
| **人工智能** | Google Gemini API (`gemini-1.5-flash`) | 邮件内容理解与分类 |
| **身份验证** | Google OAuth 2.0 | 安全授权 |
| **密钥管理** | `python-dotenv` + 环境变量 | 安全配置敏感信息 |

---

## 📦 项目架构与工作流

```mermaid
graph TD
    A[用户运行脚本] --> B(Gmail OAuth 2.0认证)；
    B -- 成功 --> C[获取邮件列表]；
    C --> D[循环处理每封邮件]；
    D --> E{提取邮件内容}；
    E --> F[调用Gemini AI进行分类]；
    F --> G[在终端输出分类结果]；
    
    B -- 失败 --> H[显示错误信息]；
    F -- API错误 --> I[记录分类失败]；
    
    style A fill:#cde4ff,stroke:#666,stroke-width:2px
    style G fill:#baffc9,stroke:#666,stroke-width:2px