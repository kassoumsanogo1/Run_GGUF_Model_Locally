# 🚀 Guide de Lancement - Modèles GGUF Locaux

Ce guide vous explique comment utiliser vos modèles GGUF localement avec deux approches : générique (simple) et avancée.

## 📁 Structure des Fichiers

```
votre_projet/
├── model/
│   ├── mistral-7b-instruct.gguf
│   ├── llama-2-7b-chat.gguf
│   └── autre_modele.gguf
├── basic_gguf.py          # Mode générique
├── advanced_gguf.py    # Mode avancé
└── README.md
```

## 🎯 Mode Générique (Recommandé pour débuter)

### Installation Rapide
```bash
pip install llama-cpp-python
```

### Configuration
1. Ouvrez `basic_gguf.py`
2. Modifiez la ligne 12 :
   ```python
   MODEL_PATH = "./model/VOTRE_FICHIER.gguf"
   ```

### Lancement
```bash
python basic_gguf.py
```

### Personnalisation du Message
Modifiez la ligne dans le code :
```python
message = "Votre question personnalisée ici"
```

### Avantages
- ✅ Simple et direct
- ✅ Test immédiat
- ✅ Idéal pour débuter
- ✅ Configuration minimale

---

## ⚡ Mode Avancé (Pour utilisateurs expérimentés)

### Installation Complète
```bash
pip install llama-cpp-python huggingface-hub tqdm requests
```

### Lancement
```bash
python advanced_gguf.py
```

### Fonctionnalités Avancées

#### 1. Détection Automatique
- Scanne automatiquement le dossier `./model/`
- Liste tous les fichiers `.gguf` disponibles
- Affiche la taille de chaque modèle

#### 2. Sélection Interactive
```
📁 Modèles GGUF trouvés dans ./model:
  1. mistral-7b-instruct.gguf (3.8 GB)
  2. llama-2-7b-chat.gguf (4.1 GB)
  3. codellama-7b.gguf (3.9 GB)

Choisissez un modèle (1-3): 
```

#### 3. Modes d'Utilisation

**Test Simple :**
```
🎯 Options:
1. Test avec votre propre message  ← Votre message personnalisé
2. Mode chat interactif            ← Conversation continue
3. Quitter
```

**Chat Interactif :**
```
💬 Mode chat interactif démarré!
Tapez 'quit' ou 'exit' pour quitter
==================================================

Vous: Bonjour, comment ça va ?
Assistant: Bonjour ! Je vais bien, merci...

Vous: Expliquez-moi Python
Assistant: Python est un langage de programmation...
```

### Configuration Avancée

#### Paramètres de Performance
```python
llm = Llama(
    model_path=model_path,
    n_ctx=2048,        # Taille du contexte (plus = plus de mémoire)
    n_threads=4,       # Threads CPU (ajustez selon votre CPU)
    n_gpu_layers=0,    # GPU layers (>0 si vous avez un GPU compatible)
    verbose=False      # Logs détaillés
)
```

#### Paramètres de Génération
```python
response = llm(
    prompt,
    max_tokens=200,    # Longueur max de la réponse
    temperature=0.7,   # Créativité (0.0-1.0)
    top_p=0.9,        # Nucleus sampling
    stop=["</s>"]     # Mots d'arrêt personnalisés
)
```

---

## 🛠 Dépannage

### Erreur : "Modèle non trouvé"
```bash
❌ Modèle non trouvé: ./model/votre_modele.gguf
```
**Solutions :**
- Vérifiez que le fichier existe dans `./model/`
- Vérifiez l'orthographe du nom de fichier
- Utilisez le chemin absolu si nécessaire

### Erreur : "llama-cpp-python non installé"
```bash
pip install llama-cpp-python
# Ou pour une version spécifique avec GPU
pip install llama-cpp-python[cuda]  # Pour NVIDIA
pip install llama-cpp-python[metal] # Pour macOS
```

### Problème de Mémoire
**Symptômes :** Le programme plante ou est très lent

**Solutions :**
- Réduisez `n_ctx` (ex: 1024 au lieu de 2048)
- Utilisez un modèle plus petit (Q4_K_M au lieu de F16)
- Réduisez `max_tokens` dans les réponses

### Performance Lente
**Optimisations :**
- Augmentez `n_threads` (selon votre CPU)
- Utilisez `n_gpu_layers` si vous avez un GPU
- Utilisez des modèles quantifiés (Q4_K_M, Q5_K_M)

---

## 📊 Recommandations par Utilisation

### 🎯 Test Rapide / Prototype
```bash
python basic_gguf.py
```
- Configuration : Mode générique
- Modèle : Q4_K_M (plus rapide)
- RAM : 8GB minimum

### 💬 Chat Interactif
```bash
python advanced_gguf.py
# Choisir option 2 : Mode chat interactif
```
- Configuration : Mode avancé
- Modèle : Q5_K_M (meilleure qualité)
- RAM : 12GB recommandé

### 🔬 Expérimentation Avancée
- Utilisez le mode avancé
- Modifiez les paramètres dans le code
- Testez différents modèles
- Ajustez température et top_p

---

## 🚀 Commandes de Lancement Rapide

### Lancement Simple
```bash
# Test basique avec Mistral
python basic_gguf.py
```

### Lancement Avancé
```bash
# Interface complète avec sélection
python advanced_gguf.py
```

### Test Rapide Personnalisé
```python
# Dans le script Python
quick_test("votre_modele.gguf", "Votre question")
```

---

## 💡 Conseils de Performance

### Pour CPU uniquement :
- Utilisez des modèles Q4_K_M ou Q5_K_M
- Définissez `n_threads` = nombre de cœurs CPU
- Limitez `n_ctx` à 2048 max

### Pour GPU (NVIDIA) :
- Installez : `pip install llama-cpp-python[cuda]`
- Définissez `n_gpu_layers=32` (ou plus selon votre GPU)
- Augmentez `n_ctx` si vous avez assez de VRAM

### Pour macOS (Metal) :
- Installez : `pip install llama-cpp-python[metal]`
- Les modèles M1/M2 gèrent bien les gros contextes

---

## 📞 Support

En cas de problème :
1. Vérifiez que votre fichier `.gguf` est valide
2. Testez d'abord le mode générique
3. Consultez les logs d'erreur complets
4. Vérifiez votre RAM disponible
5. Contactez-moi


**Happy coding! 🎉**