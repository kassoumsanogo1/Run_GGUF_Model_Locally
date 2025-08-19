#!/usr/bin/env python3
"""
Script pour tester un modèle GGUF local existant
Pour Anaconda AI Navigator
"""

import os
import sys
from pathlib import Path

def install_llama_cpp():
    """Installer llama-cpp-python si nécessaire"""
    try:
        from llama_cpp import Llama
        print("✅ llama-cpp-python déjà installé")
        return True
    except ImportError:
        print("📦 Installation de llama-cpp-python...")
        import subprocess
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "llama-cpp-python"])
            print("✅ llama-cpp-python installé avec succès")
            return True
        except subprocess.CalledProcessError:
            print("❌ Échec de l'installation de llama-cpp-python")
            return False

def find_gguf_models(model_dir="./model"):
    """Trouver tous les fichiers GGUF dans le dossier model"""
    model_path = Path(model_dir)
    
    if not model_path.exists():
        print(f"❌ Le dossier {model_dir} n'existe pas")
        return []
    
    gguf_files = list(model_path.glob("*.gguf"))
    
    if not gguf_files:
        print(f"❌ Aucun fichier .gguf trouvé dans {model_dir}")
        return []
    
    print(f"📁 Modèles GGUF trouvés dans {model_dir}:")
    for i, file in enumerate(gguf_files, 1):
        size_mb = file.stat().st_size / (1024 * 1024)
        print(f"  {i}. {file.name} ({size_mb:.1f} MB)")
    
    return gguf_files

def load_model(model_path):
    """Charger le modèle GGUF"""
    try:
        from llama_cpp import Llama
        
        print(f"🔄 Chargement du modèle: {model_path.name}")
        
        # Configuration de base pour la plupart des modèles
        llm = Llama(
            model_path=str(model_path),
            n_ctx=2048,         # Taille du contexte
            n_threads=4,        # Threads CPU
            n_gpu_layers=0,     # Utiliser CPU (mettre >0 pour GPU)
            verbose=False
        )
        
        print("✅ Modèle chargé avec succès!")
        return llm
        
    except Exception as e:
        print(f"❌ Erreur lors du chargement: {e}")
        return None

def test_model(llm, message="Bonjour, comment allez-vous?"):
    """Tester le modèle avec un message"""
    try:
        print(f"💬 Test avec le message: '{message}'")
        print("🤖 Réponse du modèle:")
        print("-" * 40)
        
        response = llm(
            message,
            max_tokens=150,     # Nombre max de tokens de réponse
            temperature=0.7,    # Créativité (0.0 = déterministe, 1.0 = créatif)
            top_p=0.9,         # Nucleus sampling
            stop=["</s>", "\n\n", "User:", "Human:"]  # Mots d'arrêt
        )
        
        result = response['choices'][0]['text'].strip()
        print(result)
        print("-" * 40)
        
        return result
        
    except Exception as e:
        print(f"❌ Erreur lors du test: {e}")
        return None

def interactive_chat(llm):
    """Mode chat interactif"""
    print("\n💬 Mode chat interactif démarré!")
    print("Tapez 'quit' ou 'exit' pour quitter")
    print("=" * 50)
    
    while True:
        user_input = input("\nVous: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'quitter']:
            print("👋 Au revoir!")
            break
        
        if not user_input:
            continue
            
        try:
            response = llm(
                user_input,
                max_tokens=200,
                temperature=0.7,
                top_p=0.9,
                stop=["</s>", "\n\n"]
            )
            
            result = response['choices'][0]['text'].strip()
            print(f"Assistant: {result}")
            
        except Exception as e:
            print(f"❌ Erreur: {e}")

def main():
    """Fonction principale"""
    print("🚀 Test de modèle GGUF local")
    print("=" * 40)
    
    # 1. Vérifier/installer les dépendances
    if not install_llama_cpp():
        return
    
    # 2. Trouver les modèles GGUF
    models = find_gguf_models()
    if not models:
        print("\n💡 Conseils:")
        print("- Placez vos fichiers .gguf dans le dossier './model/'")
        print("- Ou modifiez le chemin dans find_gguf_models()")
        return
    
    # 3. Sélectionner un modèle
    if len(models) == 1:
        selected_model = models[0]
        print(f"📦 Utilisation du modèle: {selected_model.name}")
    else:
        try:
            choice = int(input(f"\nChoisissez un modèle (1-{len(models)}): ")) - 1
            selected_model = models[choice]
        except (ValueError, IndexError):
            print("❌ Choix invalide")
            return
    
    # 4. Charger le modèle
    llm = load_model(selected_model)
    if not llm:
        return
    
    # 5. Test rapide
    print(f"\n🧪 Test rapide du modèle...")
    test_model(llm, "Expliquez-moi l'intelligence artificielle en une phrase.")
    
    # 6. Options pour la suite
    print(f"\n🎯 Options:")
    print("1. Test avec votre propre message")
    print("2. Mode chat interactif")
    print("3. Quitter")
    
    choice = input("\nVotre choix (1-3): ").strip()
    
    if choice == "1":
        custom_message = input("Entrez votre message de test: ")
        test_model(llm, custom_message)
    elif choice == "2":
        interactive_chat(llm)
    
    print("\n✅ Test terminé!")

# Fonction utilitaire pour test rapide
def quick_test(model_name=None, message="Bonjour!"):
    """
    Test rapide d'un modèle spécifique
    
    Usage:
        quick_test("mon_modele.gguf", "Comment ça va?")
    """
    if model_name:
        model_path = Path("./model") / model_name
    else:
        models = find_gguf_models()
        if not models:
            return
        model_path = models[0]
    
    if not model_path.exists():
        print(f"❌ Modèle non trouvé: {model_path}")
        return
    
    install_llama_cpp()
    llm = load_model(model_path)
    if llm:
        test_model(llm, message)

if __name__ == "__main__":
    main()

# Exemples d'utilisation après exécution:
# 
# Test rapide avec un modèle spécifique:
# quick_test("votre_modele.gguf", "Expliquez-moi Python")
#
# Test avec le premier modèle trouvé:
# quick_test(message="Écrivez un poème court")