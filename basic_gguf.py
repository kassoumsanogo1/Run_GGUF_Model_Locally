# Test simple pour Mistral 7B GGUF
import subprocess
import sys
import os

# Installer llama-cpp-python si nécessaire
try:
    from llama_cpp import Llama
except ImportError:
    print("Installation de llama-cpp-python...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "llama-cpp-python"])
    from llama_cpp import Llama

# Chemin vers votre modèle (ajustez selon votre fichier)
MODEL_PATH = "./model/mistral-7b-instruct-v0.1.Q4_K_M.gguf"  # Changez le nom du fichier

# Vérifier que le modèle existe
if not os.path.exists(MODEL_PATH):
    print(f"❌ Modèle non trouvé: {MODEL_PATH}")
    print("Modifiez MODEL_PATH avec le bon chemin vers votre fichier .gguf")
    exit()

# Charger le modèle
print("Chargement du modèle Mistral 7B...")
llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=2048,
    n_threads=4,
    verbose=False
)
print("✅ Modèle chargé!")

# Test avec un message
message = "Expliquez-moi l'intelligence artificielle en français"
print(f"\nTest: {message}")
print("Réponse:")

response = llm(
    message,
    max_tokens=100,
    temperature=0.7,
    stop=["</s>"]
)

print(response['choices'][0]['text'])
print("\n✅ Test terminé!")