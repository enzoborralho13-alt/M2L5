
from flask import Flask, render_template, request

app = Flask(__name__)

# Sugestões organizadas por área de interesse
SUGESTOES = {
    "matematica": {
        "nome": "Matemática e Ciências Exatas",
        "profissoes": [
            "Engenheiro(a)",
            "Matemático(a)",
            "Cientista de dados"
        ],
        "atividades": [
            "Resolver desafios de lógica",
            "Participar de olimpíadas de matemática",
            "Criar jogos de raciocínio"
        ]
    },
    "linguagens": {
        "nome": "Linguagens e Comunicação",
        "profissoes": [
            "Professor(a)",
            "Jornalista",
            "Escritor(a)"
        ],
        "atividades": [
            "Escrever histórias",
            "Aprender novos idiomas",
            "Participar de clubes de leitura"
        ]
    },
    "artes": {
        "nome": "Artes e Criatividade",
        "profissoes": [
            "Designer",
            "Ilustrador(a)",
            "Artista"
        ],
        "atividades": [
            "Desenhar e pintar",
            "Criar vídeos ou animações",
            "Experimentar fotografia"
        ]
    },
    "tecnologia": {
        "nome": "Tecnologia",
        "profissoes": [
            "Desenvolvedor(a) de software",
            "Designer de jogos",
            "Analista de sistemas"
        ],
        "atividades": [
            "Aprender programação",
            "Criar pequenos projetos digitais",
            "Montar jogos e aplicativos"
        ]
    },
    "biologia": {
        "nome": "Biologia e Natureza",
        "profissoes": [
            "Biólogo(a)",
            "Veterinário(a)",
            "Pesquisador(a)"
        ],
        "atividades": [
            "Observar plantas e animais",
            "Participar de projetos ambientais",
            "Visitar parques e museus de ciências"
        ]
    },
    "humanas": {
        "nome": "Ciências Humanas",
        "profissoes": [
            "Psicólogo(a)",
            "Historiador(a)",
            "Assistente social"
        ],
        "atividades": [
            "Conhecer culturas diferentes",
            "Pesquisar acontecimentos históricos",
            "Participar de projetos comunitários"
        ]
    },
    "esportes": {
        "nome": "Esportes e Movimento",
        "profissoes": [
            "Professor(a) de Educação Física",
            "Fisioterapeuta",
            "Treinador(a) esportivo(a)"
        ],
        "atividades": [
            "Experimentar modalidades esportivas",
            "Participar de atividades em equipe",
            "Aprender sobre saúde e movimento"
        ]
    },
    "administracao": {
        "nome": "Administração e Organização",
        "profissoes": [
            "Administrador(a)",
            "Empreendedor(a)",
            "Contador(a)"
        ],
        "atividades": [
            "Organizar eventos ou projetos",
            "Planejar metas",
            "Criar uma ideia de negócio fictícia"
        ]
    }
}

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/formulario")
def formulario():
    return render_template("formulario.html")

@app.route("/resultado", methods=["POST"])
def resultado():
    # Recebe as respostas do formulário
    idade_recebida = request.form.get("idade", "").strip()
    areas_recebidas = request.form.getlist("areas")
    hobby = request.form.get("hobby", "").strip()

    # Verifica a idade
    try:
        idade = int(idade_recebida)
        if idade < 13 or idade > 100:
            raise ValueError
    except ValueError:
        return render_template(
            "formulario.html",
            erro="Informe uma idade válida entre 13 e 100 anos."
        )

    # Mantém apenas áreas válidas e evita repetições
    areas_selecionadas = list(dict.fromkeys(
        area for area in areas_recebidas if area in SUGESTOES
    ))

    if not 1 <= len(areas_selecionadas) <= 3:
        return render_template(
            "formulario.html",
            erro="Selecione de 1 a 3 áreas de interesse."
        )

    if not hobby or len(hobby) > 500:
        return render_template(
            "formulario.html",
            erro="Conte um pouco sobre seus hobbies (até 500 caracteres)."
        )

    # Prepara as sugestões para resultado.html
    areas = [
        SUGESTOES[chave] for chave in areas_selecionadas
    ]

    return render_template(
        "resultado.html",
        idade=idade,
        hobby=hobby,
        areas=areas
    )

if __name__ == "__main__":
    app.run(debug=True)