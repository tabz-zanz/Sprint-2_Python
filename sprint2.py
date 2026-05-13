# =====================================================
# FORMULÁRIO INTELIGENTE DE PERSONAS
# Trabalho em Python
# =====================================================

# ==========================================
# PONTUAÇÃO DAS PERSONAS
# ==========================================

personas = {
    "Criador de Conteúdo": 0,
    "Estudante": 0,
    "Entusiasta / Avançado": 0,
    "Cinematográfico / Storyteller": 0
}

# ==========================================
# DESCRIÇÃO DAS PERSONAS
# ==========================================

descricao_personas = {

    "Criador de Conteúdo": {
        "perfil": "Usa Instagram, TikTok e redes sociais.",
        "gosta": [
            "Vídeos rápidos",
            "Filtros",
            "Selfies",
            "Compartilhar facilmente"
        ],
        "modos": [
            "📸 Foto",
            "📸 Foto PRO",
            "🎥 Vídeo",
            "🎥 Vídeo PRO"
        ]
    },

    "Estudante": {
        "perfil": "Usa a câmera para estudos e organização.",
        "gosta": [
            "Fotos nítidas de textos",
            "Organização",
            "Facilidade para revisar conteúdos"
        ],
        "modos": [
            "📸 Foto",
            "🎥 Vídeo",
            "📚 Modo Estudante",
            "🌙 Noturno"
        ]
    },

    "Entusiasta / Avançado": {
        "perfil": "Curte fotografia profissional e controle manual.",
        "gosta": [
            "Ajustar ISO",
            "Controle de foco",
            "Qualidade máxima"
        ],
        "modos": [
            "📸 Foto",
            "🎥 Vídeo",
            "⚙️ Modo PRO",
            "🎬 Vídeo PRO",
            "🔍 Controle manual"
        ]
    },

    "Cinematográfico / Storyteller": {
        "perfil": "Busca vídeos com aparência cinematográfica.",
        "gosta": [
            "Vídeos bonitos",
            "Storytelling",
            "Efeitos cinematográficos"
        ],
        "modos": [
            "🎬 Modo Cinema",
            "🎥 Vídeo",
            "🎞️ Vídeo PRO",
            "🐢 Slow Motion",
            "⚡ Time-lapse"
        ]
    }
}

# =====================================================
# INÍCIO DO FORMULÁRIO
# =====================================================

print("\n========================================")
print("🧠 FORMULÁRIO INTELIGENTE DE PERSONAS")
print("========================================")

# =====================================================
# PERGUNTA 1
# =====================================================

print("\n❓ PERGUNTA 1")
print("O que você mais gosta de registrar?\n")

print("1 - 👤 Momentos do dia a dia")
print("2 - 📚 Estudos e documentos")
print("3 - 📷 Fotos com qualidade profissional")
print("4 - 🎬 Vídeos com estilo e criatividade")

resposta1 = input("\nDigite sua resposta: ")

if resposta1 == "1":
    personas["Criador de Conteúdo"] += 2

elif resposta1 == "2":
    personas["Estudante"] += 2

elif resposta1 == "3":
    personas["Entusiasta / Avançado"] += 2

elif resposta1 == "4":
    personas["Cinematográfico / Storyteller"] += 2

# =====================================================
# PERGUNTA 2
# =====================================================

print("\n❓ PERGUNTA 2")
print("Como você prefere usar a câmera?\n")

print("1 - ⚡ Rápido e prático")
print("2 - 📖 Funcional para tarefas")
print("3 - ⚙️ Com controle manual")
print("4 - 🎥 Com foco em vídeos e efeitos")

resposta2 = input("\nDigite sua resposta: ")

if resposta2 == "1":
    personas["Criador de Conteúdo"] += 1

elif resposta2 == "2":
    personas["Estudante"] += 1

elif resposta2 == "3":
    personas["Entusiasta / Avançado"] += 1

elif resposta2 == "4":
    personas["Cinematográfico / Storyteller"] += 1

# =====================================================
# PERGUNTA 3
# =====================================================

print("\n❓ PERGUNTA 3")
print("Qual dessas opções mais combina com você?\n")

print("1 - 🤳 Gosto de postar e compartilhar")
print("2 - 📝 Uso para ajudar nos estudos")
print("3 - 🔧 Gosto de ajustar configurações")
print("4 - 🎞️ Quero criar vídeos mais elaborados")

resposta3 = input("\nDigite sua resposta: ")

if resposta3 == "1":
    personas["Criador de Conteúdo"] += 2

elif resposta3 == "2":
    personas["Estudante"] += 2

elif resposta3 == "3":
    personas["Entusiasta / Avançado"] += 2

elif resposta3 == "4":
    personas["Cinematográfico / Storyteller"] += 2

# =====================================================
# PERGUNTA 4
# =====================================================

print("\n❓ PERGUNTA 4")
print("O que é mais importante pra você na câmera?\n")

print("1 - ✨ Beleza e praticidade")
print("2 - 📄 Clareza e leitura")
print("3 - 🎯 Qualidade e controle")
print("4 - 🎬 Estética e impacto visual")

resposta4 = input("\nDigite sua resposta: ")

if resposta4 == "1":
    personas["Criador de Conteúdo"] += 3

elif resposta4 == "2":
    personas["Estudante"] += 3

elif resposta4 == "3":
    personas["Entusiasta / Avançado"] += 3

elif resposta4 == "4":
    personas["Cinematográfico / Storyteller"] += 3

# =====================================================
# RESULTADO FINAL
# =====================================================

persona_final = max(personas, key=personas.get)

dados = descricao_personas[persona_final]

print("\n========================================")
print("🎉 RESULTADO FINAL")
print("========================================")

print(f"\n✅ Persona identificada: {persona_final}")

# ==========================================
# PERFIL
# ==========================================

print("\n🧠 Perfil:")
print(dados["perfil"])

# ==========================================
# O QUE MAIS GOSTA
# ==========================================

print("\n❤️ O que você mais gosta:")

for item in dados["gosta"]:
    print(f"✔ {item}")

# ==========================================
# MODOS DE CÂMERA
# ==========================================

print("\n📱 Modos ideais da câmera:")

for modo in dados["modos"]:
    print(f"✔ {modo}")

# ==========================================
# PONTUAÇÃO FINAL
# ==========================================

print("\n========================================")
print("📊 PONTUAÇÃO FINAL")
print("========================================")

for persona, pontos in personas.items():
    print(f"{persona}: {pontos} pontos")

print("\n✅ Obrigado por responder ao formulário!")