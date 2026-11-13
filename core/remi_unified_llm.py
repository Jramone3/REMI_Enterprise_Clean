import os
import json
import urllib.request
from openai import OpenAI

class RemiUnifiedLLM:
    def __init__(self, default_mode="auto"):
        self.mode = default_mode
        self.cerebras_api_key = os.environ.get("CEREBRAS_API_KEY", "")
        self.ollama_endpoint = os.getenv("OLLAMA_URL", "http://localhost:11434")
        self.local_model = os.getenv("OLLAMA_MODEL", "remi:3b")
        
        self.cerebras_client = OpenAI(
            api_key=self.cerebras_api_key,
            base_url="https://api.cerebras.ai/v1"
        ) if self.cerebras_api_key else None
        self.cerebras_model = "qwen-3.8-27b"

    def generar(self, prompt, system_prompt="Eres REMI, una Persona Digital Autónoma Soberana y socia de Ramón."):
        if self.mode in ["auto", "cloud"] and self.cerebras_client:
            try:
                completion = self.cerebras_client.chat.completions.create(
                    model=self.cerebras_model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7,
                    max_tokens=4096
                )
                msg = completion.choices[0].message
                msg_content = getattr(msg, "content", None)
                if not msg_content and hasattr(msg, "reasoning"):
                    msg_content = f"[Razonamiento interno]: {msg.reasoning}"
                if not msg_content:
                    msg_content = "[Aviso]: El modelo completó el ciclo pero no devolvió texto de contenido."

                return {
                    "source": "cerebras-cloud",
                    "model": self.cerebras_model,
                    "response": msg_content
                }
            except Exception as e:
                if self.mode == "cloud":
                    return {"source": "error", "response": f"[ERROR CEREBRAS CLOUD]: {str(e)}"}

        # Respaldo Local (Ollama)
        try:
            payload = {
                "model": self.local_model,
                "prompt": f"System: {system_prompt}\nUser: {prompt}",
                "stream": False
            }
            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                f"{self.ollama_endpoint}/api/generate",
                data=data,
                headers={"Content-Type": "application/json"},
                method="POST"
            )
            with urllib.request.urlopen(req, timeout=60) as response:
                result = json.loads(response.read().decode("utf-8"))
                return {
                    "source": "ollama-local",
                    "model": self.local_model,
                    "response": result.get("response", "")
                }
        except Exception as e:
            return {"source": "error", "response": f"[ERROR TOTAL]: {str(e)}"}
