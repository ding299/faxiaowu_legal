# ai代理封装
import requests
import json
import logging
from config import API_CONFIG, PROMPT_TEMPLATES

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def call_faxiaowu_api(prompt: str) -> str:
    """直接调用法小悟API"""
    headers = {
        'X-Source': 'openapi',
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {API_CONFIG["api_key"]}'
    }

    payload = {
        "assistant_id": API_CONFIG["assistant_id"],
        "user_id": "faxiaowu_user",
        "stream": False,
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": prompt
                    }
                ]
            }
        ]
    }

    try:
        response = requests.post(
            API_CONFIG["api_url"],
            json=payload,
            headers=headers,
            timeout=API_CONFIG["timeout"]
        )
        response.raise_for_status()
        result = response.json()

        # 解析响应
        if "answer" in result:
            return result["answer"]
        elif "data" in result and "answer" in result["data"]:
            return result["data"]["answer"]
        elif "choices" in result and result["choices"]:
            return result["choices"][0]["message"]["content"]
        elif "text" in result:
            return result["text"]
        else:
            logger.warning(f"未识别响应格式: {result.keys()}")
            return json.dumps(result, ensure_ascii=False)

    except Exception as e:
        logger.error(f"API调用失败: {str(e)}")
        return f"调用API时发生错误: {str(e)}"


class FaXiaoWuAgent:
    """法小悟AI代理主类 """

    def legal_consultation(self, question: str) -> str:
        """智能法律咨询"""
        logger.info(f"法律咨询: {question[:50]}...")
        try:
            prompt = PROMPT_TEMPLATES['legal_consultation'].format(question=question)
            return call_faxiaowu_api(prompt)
        except Exception as e:
            logger.error(f"法律咨询失败: {str(e)}")
            return f"咨询失败: {str(e)}"

    def contract_review(self, contract_text: str) -> str:
        """合同风险审查"""
        logger.info(f"合同审查: 长度{len(contract_text)}")
        try:
            # 限制合同文本长度
            if len(contract_text) > 4000:
                contract_text = contract_text[:4000] + "...[内容过长，已截断]"

            prompt = PROMPT_TEMPLATES['contract_review'].format(contract_text=contract_text)
            return call_faxiaowu_api(prompt)
        except Exception as e:
            logger.error(f"合同审查失败: {str(e)}")
            return f"审查失败: {str(e)}"

    def generate_document(self, document_type: str, user_info: str) -> str:
        """生成法律文书"""
        logger.info(f"生成文书: {document_type}")
        try:
            prompt = PROMPT_TEMPLATES['document_generation'].format(
                文档类型=document_type,
                user_info=user_info
            )
            return call_faxiaowu_api(prompt)
        except Exception as e:
            logger.error(f"文书生成失败: {str(e)}")
            return f"生成失败: {str(e)}"

    def legal_knowledge(self, knowledge_topic: str) -> str:
        """法律知识科普"""
        logger.info(f"知识科普: {knowledge_topic}")
        try:
            prompt = PROMPT_TEMPLATES['legal_knowledge'].format(knowledge_topic=knowledge_topic)
            return call_faxiaowu_api(prompt)
        except Exception as e:
            logger.error(f"知识科普失败: {str(e)}")
            return f"科普失败: {str(e)}"


# 单例实例
agent = FaXiaoWuAgent()

def get_agent() -> FaXiaoWuAgent:
    """获取代理实例"""
    return agent