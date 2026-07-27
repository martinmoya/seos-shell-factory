"""
SEOS Shell Script Factory Plugin.
Generates bash scripts, writes them to disk, and makes them executable.
"""
import os
from agents.base_agent import BaseAgent
from pathlib import Path

class ShellScriptAgent(BaseAgent):
    description = "Shell Script Factory (Bash). Usage: /shell <description>"

    def execute(self, argument: str) -> str:
        if not argument.strip():
            return "Usage: /shell <description of the script>"

        # 1. Pedirle al LLM que genere el script en un bloque Markdown
        prompt = (
            f"Generate a robust bash shell script for Linux. Requirement: {argument}. "
            "Include the shebang (#!/bin/bash), error handling (set -e), and comments explaining each step. "
            "Return ONLY the raw code inside a markdown block."
        )
        
        response = self.context.llm.generate(prompt)

        project = self.context.project
        if project:
            # 2. Extracción a prueba de balas (dividir por backticks)
            if "```" in response:
                code_parts = response.split("```")
                if len(code_parts) >= 3:
                    code_block = code_parts[1]
                    
                    # Quitar la palabra 'bash' o 'sh' si el LLM la puso al principio
                    if "\n" in code_block:
                        first_line = code_block.split("\n", 1)[0].strip()
                        if first_line in ["bash", "sh", "shell"]:
                            code = code_block.split("\n", 1)[1]
                        else:
                            code = code_block
                    else:
                        code = code_block
                        
                    # 3. Guardar en disco
                    target_dir = Path(project.root) / "scripts"
                    target_dir.mkdir(parents=True, exist_ok=True)
                    
                    # Generar un nombre de archivo seguro
                    # (Reemplazamos espacios y dejamos todo en minúsculas para el nombre)
                    safe_name = argument.lower().replace(" ", "_").replace("/", "_")[:30]
                    if not safe_name:
                        safe_name = "script"
                        
                    fname = f"{safe_name}.sh"
                    filepath = target_dir / fname
                    
                    filepath.write_text(code.strip() + "\n", encoding="utf-8")
                    
                    # 4. ¡Magia de Linux! Darle permisos de ejecución (chmod +x)
                    try:
                        # 0o755 significa: rwx r-x r-x (El dueño puede ejecutar, los demás leer/ejecutar)
                        filepath.chmod(0o755)
                        perm_note = " (Made executable with chmod +x)"
                    except Exception:
                        perm_note = " (Note: Could not set executable permissions automatically. Run: chmod +x)"
                    
                    # Auditoría y Métricas
                    self.context.audit_service.log_action("CREATE", filepath)
                    self.context.metrics_service.add_file_created()
                    
                    return f"✅ Autonomous Execution Complete. File written to disk{perm_note}:\nscripts/{fname}"
            else:
                # Fallback si el LLM no usó backticks
                target_dir = Path(project.root) / "scripts"
                target_dir.mkdir(parents=True, exist_ok=True)
                filepath = target_dir / "script.sh"
                filepath.write_text(response.strip() + "\n", encoding="utf-8")
                try:
                    filepath.chmod(0o755)
                except Exception:
                    pass
                return f"✅ Autonomous Execution Complete. File written to disk:\nscripts/script.sh"

        return response

def register_plugin(agent_manager, context):
    """This function is called by PluginManager to register the plugin's agents."""
    agent_manager.register("shell", ShellScriptAgent(context))