# app.py - Editor Lua Completo para Streamlit
import streamlit as st
import json
import os
import re
import time
from datetime import datetime
import pandas as pd

# Configuração da página (DEVE ser a primeira chamada do Streamlit)
st.set_page_config(
    page_title="LuaLearn IDE - Editor Educacional Lua",
    page_icon="🔷",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# ESTILOS CSS PERSONALIZADOS (Tema Dark Moderno)
# ============================================================================
st.markdown("""
<style>
    /* Tema dark profissional inspirado em VS Code */
    .stApp {
        background-color: #1a1b26;
    }
    
    /* Animações suaves */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    /* Cabeçalho principal */
    .main-header {
        background: linear-gradient(135deg, #7aa2f7 0%, #bb9af7 50%, #9ece6a 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
        color: white;
        animation: fadeIn 0.5s ease-out;
        box-shadow: 0 4px 20px rgba(122, 162, 247, 0.2);
    }
    
    .main-header h1 {
        margin: 0;
        font-size: 2.2rem;
        font-weight: 600;
        letter-spacing: -0.5px;
    }
    
    .main-header p {
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
        font-size: 1.1rem;
    }
    
    /* Container do editor */
    .editor-container {
        background-color: #16161e;
        border: 1px solid #292e42;
        border-radius: 12px;
        overflow: hidden;
        margin-bottom: 1rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }
    
    /* Console de saída */
    .console-output {
        background-color: #16161e;
        border: 1px solid #292e42;
        border-radius: 8px;
        padding: 1rem;
        font-family: 'JetBrains Mono', 'Fira Code', monospace;
        height: 300px;
        overflow-y: auto;
        font-size: 13px;
        line-height: 1.6;
        animation: fadeIn 0.3s ease-out;
    }
    
    .console-line {
        padding: 2px 0;
        border-bottom: 1px solid #292e4222;
        display: flex;
        gap: 8px;
    }
    
    .console-prompt {
        color: #7aa2f7;
        font-weight: bold;
        opacity: 0.7;
    }
    
    .console-log {
        color: #9ece6a;
    }
    
    .console-error {
        color: #f7768e;
        background: #f7768e22;
        padding: 4px 8px;
        border-radius: 4px;
    }
    
    .console-warn {
        color: #e0af68;
    }
    
    /* Painel de variáveis */
    .variables-panel {
        background-color: #16161e;
        border: 1px solid #292e42;
        border-radius: 8px;
        padding: 1rem;
        animation: fadeIn 0.3s ease-out;
    }
    
    .variable-row {
        display: grid;
        grid-template-columns: 120px 80px 1fr;
        gap: 16px;
        padding: 10px;
        border-bottom: 1px solid #292e42;
        font-family: 'JetBrains Mono', monospace;
        font-size: 13px;
    }
    
    .variable-row.header {
        color: #737aa2;
        font-weight: 600;
        text-transform: uppercase;
        font-size: 11px;
        letter-spacing: 0.5px;
        border-bottom: 2px solid #292e42;
    }
    
    .variable-name {
        color: #bb9af7;
    }
    
    .variable-type {
        color: #73daca;
    }
    
    .variable-value {
        color: #c0caf5;
    }
    
    /* Biblioteca de scripts */
    .library-container {
        background-color: #16161e;
        border: 1px solid #292e42;
        border-radius: 12px;
        padding: 1.2rem;
        height: calc(100vh - 200px);
        overflow-y: auto;
    }
    
    .library-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1.5rem;
        padding-bottom: 0.8rem;
        border-bottom: 2px solid #292e42;
    }
    
    .library-header h3 {
        margin: 0;
        color: #7aa2f7;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .category-item {
        margin-bottom: 1.5rem;
    }
    
    .category-title {
        color: #737aa2;
        font-weight: 600;
        font-size: 0.9rem;
        text-transform: uppercase;
        margin-bottom: 0.8rem;
        padding-left: 0.5rem;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 5px;
    }
    
    .category-title:hover {
        color: #7aa2f7;
    }
    
    .script-item {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0.6rem 1rem;
        margin: 0.2rem 0;
        border-radius: 6px;
        cursor: pointer;
        transition: all 0.2s;
        background-color: #1a1b26;
        border: 1px solid transparent;
    }
    
    .script-item:hover {
        background-color: #292e42;
        border-color: #7aa2f7;
        transform: translateX(4px);
    }
    
    .script-item.active {
        background-color: #7aa2f7;
        border-color: #7aa2f7;
    }
    
    .script-item.active .script-name {
        color: #16161e;
        font-weight: 500;
    }
    
    .script-name {
        color: #c0caf5;
        font-size: 0.9rem;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    
    .favorite-icon {
        color: #737aa2;
        transition: all 0.2s;
    }
    
    .favorite-icon.active {
        color: #ff9e64;
    }
    
    .favorite-icon:hover {
        color: #ff9e64;
        transform: scale(1.1);
    }
    
    /* Botões personalizados */
    .stButton > button {
        background-color: #7aa2f7;
        color: #16161e;
        border: none;
        border-radius: 8px;
        font-weight: 500;
        padding: 0.5rem 1rem;
        transition: all 0.2s;
        box-shadow: 0 2px 8px rgba(122, 162, 247, 0.2);
    }
    
    .stButton > button:hover {
        background-color: #89b4fa;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(122, 162, 247, 0.4);
    }
    
    .stButton > button:active {
        transform: translateY(0);
    }
    
    /* Botão secundário */
    .secondary-button > button {
        background-color: #292e42;
        color: #c0caf5;
        box-shadow: none;
    }
    
    .secondary-button > button:hover {
        background-color: #364a82;
    }
    
    /* Barra de busca */
    .search-box {
        background-color: #1a1b26;
        border: 1px solid #292e42;
        border-radius: 8px;
        padding: 0.6rem 1rem;
        color: #c0caf5;
        width: 100%;
        margin-bottom: 1rem;
    }
    
    .search-box:focus {
        outline: none;
        border-color: #7aa2f7;
    }
    
    /* Status bar */
    .status-bar {
        background-color: #16161e;
        border-top: 1px solid #292e42;
        padding: 0.8rem 2rem;
        margin-top: 2rem;
        display: flex;
        justify-content: space-between;
        color: #737aa2;
        font-size: 0.8rem;
    }
    
    /* Loading animation */
    .executing-animation {
        display: flex;
        align-items: center;
        gap: 8px;
        color: #7aa2f7;
        animation: pulse 1.5s infinite;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #16161e;
        border-radius: 10px;
        padding: 4px;
        gap: 4px;
    }
    
    .stTabs [data-baseweb="tab"] {
        color: #737aa2;
        border-radius: 6px;
        padding: 0.5rem 1rem;
        transition: all 0.2s;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #292e42;
        color: #7aa2f7;
    }
    
    /* Scrollbar personalizada */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #16161e;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #292e42;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #364a82;
    }
    
    /* Cards e containers */
    .info-card {
        background-color: #16161e;
        border: 1px solid #292e42;
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    
    /* Badges */
    .badge {
        display: inline-block;
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 0.7rem;
        font-weight: 600;
        text-transform: uppercase;
    }
    
    .badge-success {
        background-color: #9ece6a22;
        color: #9ece6a;
        border: 1px solid #9ece6a;
    }
    
    .badge-info {
        background-color: #7aa2f722;
        color: #7aa2f7;
        border: 1px solid #7aa2f7;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# INICIALIZAÇÃO DO ESTADO DA SESSÃO
# ============================================================================
def init_session_state():
    """Inicializa todas as variáveis de estado da sessão"""
    if 'scripts' not in st.session_state:
        st.session_state.scripts = [
            {
                "id": "1",
                "name": "hello_world.lua",
                "content": "-- Meu primeiro script em Lua\nprint('Olá, Mundo!')",
                "category": "Básico",
                "favorite": True,
                "created": "2024-01-15"
            },
            {
                "id": "2",
                "name": "variaveis.lua",
                "content": "-- Exemplo de variáveis\nlocal nome = 'Maria'\nlocal idade = 25\nlocal altura = 1.65\nprint('Nome: ' .. nome)\nprint('Idade: ' .. idade)",
                "category": "Básico",
                "favorite": False,
                "created": "2024-01-16"
            },
            {
                "id": "3",
                "name": "condicionais.lua",
                "content": "-- Estruturas condicionais\nlocal nota = 8\n\nif nota >= 7 then\n    print('Aprovado!')\nelseif nota >= 5 then\n    print('Recuperação')\nelse\n    print('Reprovado')\nend",
                "category": "Intermediário",
                "favorite": True,
                "created": "2024-01-17"
            },
            {
                "id": "4",
                "name": "loops.lua",
                "content": "-- Exemplos de loops\n-- Loop for\nfor i = 1, 5 do\n    print('Contagem: ' .. i)\nend\n\n-- Loop while\nlocal x = 1\nwhile x <= 3 do\n    print('x = ' .. x)\n    x = x + 1\nend",
                "category": "Intermediário",
                "favorite": False,
                "created": "2024-01-18"
            },
            {
                "id": "5",
                "name": "funcoes.lua",
                "content": "-- Funções em Lua\nfunction saudacao(nome)\n    return 'Olá, ' .. nome .. '!'\nend\n\nfunction soma(a, b)\n    return a + b\nend\n\nprint(saudacao('Estudante'))\nprint('Soma: ' .. soma(10, 5))",
                "category": "Avançado",
                "favorite": False,
                "created": "2024-01-19"
            },
            {
                "id": "6",
                "name": "tabelas.lua",
                "content": "-- Trabalhando com tabelas\nlocal pessoa = {\n    nome = 'João',\n    idade = 30,\n    cidade = 'São Paulo'\n}\n\nprint('Nome: ' .. pessoa.nome)\nprint('Idade: ' .. pessoa.idade)\n\n-- Percorrendo tabela\nfor chave, valor in pairs(pessoa) do\n    print(chave .. ': ' .. valor)\nend",
                "category": "Avançado",
                "favorite": True,
                "created": "2024-01-20"
            }
        ]
    
    if 'current_script' not in st.session_state:
        st.session_state.current_script = None
    
    if 'output' not in st.session_state:
        st.session_state.output = []
    
    if 'variables' not in st.session_state:
        st.session_state.variables = []
    
    if 'editor_content' not in st.session_state:
        st.session_state.editor_content = """-- 🔷 LuaLearn IDE - Editor Educacional
-- Escreva seu código Lua aqui e clique em Executar

-- 📝 Exemplos para testar:

-- 1. Variáveis e tipos
local nome = "Estudante Lua"
local versao = "5.4"
local ativo = true
local numero = 42

print("Bem-vindo, " .. nome)
print("Versão: " .. versao)

-- 2. Estruturas condicionais
if numero > 40 then
    print("Número maior que 40")
end

-- 3. Loops
for i = 1, 3 do
    print("Contagem: " .. i)
end

-- 4. Funções
function quadrado(x)
    return x * x
end

print("Quadrado de 5: " .. quadrado(5))

-- 💡 Dica: Use print() para ver resultados no console
"""
    
    if 'search_term' not in st.session_state:
        st.session_state.search_term = ""
    
    if 'expanded_categories' not in st.session_state:
        st.session_state.expanded_categories = {
            "Básico": True,
            "Intermediário": True,
            "Avançado": True,
            "Favoritos": True
        }
    
    if 'is_executing' not in st.session_state:
        st.session_state.is_executing = False

# ============================================================================
# FUNÇÕES DO SIMULADOR LUA
# ============================================================================
def execute_lua(code):
    """
    Simula a execução de código Lua
    Extrai prints e variáveis para fins educacionais
    """
    output = []
    variables = []
    errors = []
    
    lines = code.split('\n')
    line_number = 0
    
    try:
        for line in lines:
            line_number += 1
            line = line.strip()
            
            if not line or line.startswith('--'):
                continue
            
            # Capturar prints
            print_matches = re.findall(r'print\(([^)]+)\)', line)
            for match in print_matches:
                # Remover aspas se houver
                content = match.strip('\'"')
                output.append({
                    "type": "log", 
                    "content": content,
                    "line": line_number
                })
            
            # Detectar declarações de variáveis locais
            var_match = re.search(r'local\s+(\w+)\s*=\s*(.+)', line)
            if var_match:
                var_name = var_match.group(1)
                var_value = var_match.group(2).strip()
                
                # Determinar tipo aproximado
                if var_value.startswith('"') or var_value.startswith("'"):
                    var_type = "string"
                    var_value = var_value.strip('\'"')
                elif var_value.lower() in ['true', 'false']:
                    var_type = "boolean"
                    var_value = var_value.lower() == 'true'
                elif re.match(r'^-?\d+\.?\d*$', var_value):
                    var_type = "number"
                    var_value = float(var_value) if '.' in var_value else int(var_value)
                elif var_value.startswith('{'):
                    var_type = "table"
                else:
                    var_type = "unknown"
                
                variables.append({
                    "name": var_name,
                    "value": str(var_value),
                    "type": var_type,
                    "line": line_number
                })
            
            # Detectar funções
            func_match = re.search(r'function\s+(\w+)\s*\(', line)
            if func_match:
                variables.append({
                    "name": func_match.group(1) + "()",
                    "value": "function",
                    "type": "function",
                    "line": line_number
                })
    
    except Exception as e:
        errors.append({
            "type": "error",
            "content": f"Erro de execução: {str(e)}",
            "line": line_number
        })
    
    return output, variables, errors

def get_script_categories():
    """Organiza scripts por categoria"""
    categories = {}
    
    # Scripts favoritos
    favorites = [s for s in st.session_state.scripts if s.get('favorite', False)]
    if favorites:
        categories["⭐ Favoritos"] = favorites
    
    # Scripts por categoria
    for script in st.session_state.scripts:
        cat = script.get('category', 'Geral')
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(script)
    
    return categories

def toggle_favorite(script_id):
    """Alterna o status de favorito de um script"""
    for script in st.session_state.scripts:
        if script['id'] == script_id:
            script['favorite'] = not script.get('favorite', False)
            break

def load_script(script_id):
    """Carrega um script para o editor"""
    for script in st.session_state.scripts:
        if script['id'] == script_id:
            st.session_state.editor_content = script['content']
            st.session_state.current_script = script
            st.session_state.output = []
            st.session_state.variables = []
            return True
    return False

def save_current_script(name, category):
    """Salva o script atual"""
    new_script = {
        "id": str(len(st.session_state.scripts) + 1),
        "name": name if name.endswith('.lua') else name + '.lua',
        "content": st.session_state.editor_content,
        "category": category,
        "favorite": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    st.session_state.scripts.append(new_script)
    st.session_state.current_script = new_script
    return new_script

# ============================================================================
# COMPONENTES DA INTERFACE
# ============================================================================
def render_header():
    """Renderiza o cabeçalho da aplicação"""
    st.markdown("""
    <div class="main-header">
        <h1>🔷 LuaLearn IDE</h1>
        <p>Editor educacional de Lua • Aprenda programação de forma interativa e offline</p>
    </div>
    """, unsafe_allow_html=True)

def render_library_sidebar():
    """Renderiza a biblioteca de scripts na sidebar"""
    with st.sidebar:
        st.markdown("### 📚 Biblioteca de Scripts")
        
        # Busca
        st.session_state.search_term = st.text_input(
            "🔍 Buscar scripts",
            placeholder="Nome ou categoria...",
            key="search_input"
        )
        
        # Botão novo script
        if st.button("➕ Novo Script", use_container_width=True, type="primary"):
            st.session_state.editor_content = "-- Novo script Lua\n\n"
            st.session_state.current_script = None
            st.session_state.output = []
            st.session_state.variables = []
            st.rerun()
        
        st.divider()
        
        # Organizar scripts por categoria
        categories = get_script_categories()
        
        # Filtrar por busca
        search_term = st.session_state.search_term.lower() if st.session_state.search_term else ""
        
        # Renderizar categorias
        for category, scripts in categories.items():
            # Filtrar scripts se houver busca
            if search_term:
                scripts = [s for s in scripts if 
                          search_term in s['name'].lower() or 
                          search_term in s.get('category', '').lower()]
                if not scripts:
                    continue
            
            # Toggle da categoria
            col1, col2 = st.columns([6, 1])
            with col1:
                expand = st.checkbox(
                    f"**{category}** ({len(scripts)})",
                    value=st.session_state.expanded_categories.get(category, True),
                    key=f"exp_{category}"
                )
                st.session_state.expanded_categories[category] = expand
            
            if expand:
                for script in scripts:
                    # Verificar se é o script atual
                    is_active = (st.session_state.current_script and 
                                st.session_state.current_script['id'] == script['id'])
                    
                    cols = st.columns([5, 1])
                    with cols[0]:
                        # Nome do script
                        btn_label = f"📄 {script['name']}"
                        if st.button(
                            btn_label,
                            key=f"script_{script['id']}",
                            use_container_width=True,
                            type="secondary" if not is_active else "primary"
                        ):
                            load_script(script['id'])
                            st.rerun()
                    
                    with cols[1]:
                        # Botão de favorito
                        favorite = script.get('favorite', False)
                        fav_icon = "⭐" if favorite else "☆"
                        if st.button(
                            fav_icon,
                            key=f"fav_{script['id']}",
                            help="Favorito" if favorite else "Adicionar aos favoritos"
                        ):
                            toggle_favorite(script['id'])
                            st.rerun()
            
            st.divider()
        
        # Estatísticas
        st.markdown("### 📊 Estatísticas")
        total_scripts = len(st.session_state.scripts)
        total_favs = len([s for s in st.session_state.scripts if s.get('favorite', False)])
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Scripts", total_scripts)
        with col2:
            st.metric("Favoritos", total_favs)

def render_editor():
    """Renderiza o editor de código principal"""
    st.markdown("### ✏️ Editor Lua")
    
    # Toolbar
    toolbar_cols = st.columns([1, 1, 1, 2])
    
    with toolbar_cols[0]:
        execute_btn = st.button(
            "▶️ Executar",
            type="primary",
            use_container_width=True,
            disabled=st.session_state.is_executing
        )
        if execute_btn:
            st.session_state.is_executing = True
            with st.spinner("Executando script..."):
                time.sleep(0.5)  # Simular processamento
                output, variables, errors = execute_lua(st.session_state.editor_content)
                if errors:
                    st.session_state.output = errors
                else:
                    st.session_state.output = output
                st.session_state.variables = variables
            st.session_state.is_executing = False
            st.rerun()
    
    with toolbar_cols[1]:
        if st.button("💾 Salvar", use_container_width=True, type="secondary"):
            # Dialog para salvar
            with st.popover("Salvar Script"):
                st.markdown("### Salvar Script")
                script_name = st.text_input("Nome do script", value="meu_script.lua")
                category = st.selectbox(
                    "Categoria",
                    ["Básico", "Intermediário", "Avançado", "Testes", "Meus Scripts"]
                )
                if st.button("Confirmar", type="primary"):
                    save_current_script(script_name, category)
                    st.success("Script salvo com sucesso!")
                    st.rerun()
    
    with toolbar_cols[2]:
        if st.button("📂 Carregar", use_container_width=True, type="secondary"):
            st.info("Selecione um script na biblioteca ao lado")
    
    with toolbar_cols[3]:
        if st.session_state.current_script:
            st.markdown(f"""
            <div style="text-align: right; color: #737aa2;">
                <span class="badge badge-info">📄 {st.session_state.current_script['name']}</span>
            </div>
            """, unsafe_allow_html=True)
    
    # Container do editor
    st.markdown('<div class="editor-container">', unsafe_allow_html=True)
    
    # Importar streamlit-ace dinamicamente
    try:
        from streamlit_ace import st_ace
        
        # Editor ACE
        content = st_ace(
            value=st.session_state.editor_content,
            language='lua',
            theme='monokai',
            keybinding='vscode',
            font_size=14,
            tab_size=4,
            show_gutter=True,
            show_print_margin=False,
            wrap=True,
            auto_update=True,
            min_lines=20,
            key="lua_editor",
            options={
                "enableBasicAutocompletion": True,
                "enableLiveAutocompletion": True,
                "fontFamily": "JetBrains Mono, Fira Code, monospace",
                "highlightActiveLine": True,
                "showLineNumbers": True,
                "showFoldWidgets": True,
                "showPrintMargin": False
            }
        )
        
        if content != st.session_state.editor_content:
            st.session_state.editor_content = content
            
    except ImportError:
        # Fallback para textarea simples se streamlit-ace não estiver disponível
        st.warning("Para melhor experiência, instale streamlit-ace: pip install streamlit-ace")
        content = st.text_area(
            "Editor Lua",
            value=st.session_state.editor_content,
            height=400,
            key="lua_editor_fallback"
        )
        st.session_state.editor_content = content
    
    st.markdown('</div>', unsafe_allow_html=True)

def render_output_panels():
    """Renderiza os painéis de console, variáveis e monitor"""
    tab1, tab2, tab3 = st.tabs(["📟 Console", "📊 Variáveis", "📈 Monitor"])
    
    with tab1:
        st.markdown("### Console de Saída")
        
        # Status de execução
        if st.session_state.is_executing:
            st.markdown("""
            <div class="executing-animation">
                <span>⚡</span> Executando script...
            </div>
            """, unsafe_allow_html=True)
        
        # Console output
        console_html = '<div class="console-output">'
        
        if st.session_state.output:
            for line in st.session_state.output:
                line_type = line.get('type', 'log')
                line_content = line.get('content', '')
                line_number = line.get('line', '')
                
                if line_type == 'error':
                    console_html += f'<div class="console-line"><span class="console-prompt">[Erro]</span> <span class="console-error">{line_content}</span></div>'
                elif line_type == 'warn':
                    console_html += f'<div class="console-line"><span class="console-prompt">[Aviso]</span> <span class="console-warn">{line_content}</span></div>'
                else:
                    console_html += f'<div class="console-line"><span class="console-prompt">{">>>"}</span> <span class="console-log">{line_content}</span></div>'
        else:
            console_html += '<div class="console-line"><span class="console-prompt">>>> Pronto para executar...</span></div>'
        
        console_html += '</div>'
        st.markdown(console_html, unsafe_allow_html=True)
        
        # Botão limpar console
        if st.button("🧹 Limpar Console", key="clear_console"):
            st.session_state.output = []
            st.rerun()
    
    with tab2:
        st.markdown("### Painel de Variáveis")
        
        if st.session_state.variables:
            # Cabeçalho
            col1, col2, col3, col4 = st.columns([2, 1, 2, 1])
            with col1:
                st.markdown("**Nome**")
            with col2:
                st.markdown("**Tipo**")
            with col3:
                st.markdown("**Valor**")
            with col4:
                st.markdown("**Linha**")
            
            st.divider()
            
            # Variáveis
            for var in st.session_state.variables:
                col1, col2, col3, col4 = st.columns([2, 1, 2, 1])
                with col1:
                    st.code(var['name'], language="text")
                with col2:
                    badge_color = "🔵" if var['type'] == "number" else "🟢" if var['type'] == "string" else "🟠"
                    st.markdown(f"{badge_color} {var['type']}")
                with col3:
                    st.code(var['value'], language="text")
                with col4:
                    st.caption(f"L{var.get('line', '?')}")
        else:
            st.info("Nenhuma variável detectada. Execute um script para ver as variáveis aqui.")
    
    with tab3:
        st.markdown("### Monitor de Execução")
        
        # Métricas
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Linhas executadas", len(st.session_state.output))
        with col2:
            st.metric("Variáveis detectadas", len(st.session_state.variables))
        with col3:
            fav_count = len([s for s in st.session_state.scripts if s.get('favorite', False)])
            st.metric("Scripts favoritos", fav_count)
        
        st.divider()
        
        # Timeline de execução
        if st.session_state.output:
            st.markdown("#### Timeline de Execução")
            for i, line in enumerate(st.session_state.output):
                with st.expander(f"Passo {i+1}: {line.get('content', '')[:50]}..."):
                    st.json(line)
        else:
            st.info("Execute um script para ver o monitor de execução")

def render_status_bar():
    """Renderiza a barra de status inferior"""
    st.divider()
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.markdown("🔷 **LuaLearn IDE** v1.0")
    with col2:
        st.markdown("📚 **Total scripts:** " + str(len(st.session_state.scripts)))
    with col3:
        st.markdown("⚡ **Modo:** Educacional")
    with col4:
        st.markdown("🔒 **Ambiente:** Offline/Simulado")
    with col5:
        st.markdown("💡 **Dica:** Use `print()` para depuração")

# ============================================================================
# FUNÇÃO PRINCIPAL
# ============================================================================
def main():
    """Função principal da aplicação"""
    
    # Inicializar estado da sessão
    init_session_state()
    
    # Renderizar cabeçalho
    render_header()
    
    # Layout principal
    main_col = st.columns([1, 2.5])[1]  # Coluna principal (editor + painéis)
    
    with st.sidebar:
        render_library_sidebar()
    
    with main_col:
        # Editor
        render_editor()
        
        # Espaçamento
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Painéis de saída
        render_output_panels()
    
    # Barra de status
    render_status_bar()
    
    # Informações adicionais no expander
    with st.expander("📘 Ajuda - Aprenda Lua"):
        st.markdown("""
        ### Sintaxe Básica de Lua
        
        **Variáveis:**
        ```lua
        local nome = "João"        -- string
        local idade = 25            -- number
        local ativo = true          -- boolean
        local frutas = {"maçã", "banana"}  -- table
        ```
        
        **Estruturas Condicionais:**
        ```lua
        if idade >= 18 then
            print("Maior de idade")
        else
            print("Menor de idade")
        end
        ```
        
        **Loops:**
        ```lua
        -- for loop
        for i = 1, 10 do
            print(i)
        end
        
        -- while loop
        local x = 1
        while x <= 5 do
            print(x)
            x = x + 1
        end
        ```
        
        **Funções:**
        ```lua
        function soma(a, b)
            return a + b
        end
        ```
        
        **Comandos Úteis:**
        - `print()` - Exibe mensagens no console
        - `type(var)` - Mostra o tipo da variável
        - `#tabela` - Tamanho da tabela
        
        > 💡 **Dica:** Todos os scripts são salvos localmente no seu navegador!
        """)

# ============================================================================
# EXECUÇÃO
# ============================================================================
if __name__ == "__main__":
    main()
