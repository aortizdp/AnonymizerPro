# frontend/config.py
import os

GITHUB_REPO_URL = os.environ.get("GITHUB_REPO_URL") or "https://github.com/aortizdp/AnonymizerPro"
BMC_URL = os.environ.get("BMC_URL") or "https://www.buymeacoffee.com/aortizdp"
PERSONAL_WEB_URL = os.environ.get("PERSONAL_WEB_URL") or "https://albert.thedepablos.com"

GITHUB_PRIVACY_MSG = {
    "English": "For privacy concerns, you can audit the source code on GitHub.",
    "Català": "Per a dubtes sobre privacitat, podeu consultar el repositori de GitHub.",
    "Español": "Para dudas sobre privacidad, puede consultar el repositorio de GitHub.",
    "Français": "Pour toute question sur la confidentialité, consultez GitHub.",
    "Deutsch": "Bei Datenschutzbedenken prüfen Sie den Code auf GitHub."
}
