import flet as ft
import os
import webbrowser
import urllib.parse

# --- CLASSE DE MATERIAIS ---
class ItemMaterial:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

def main(page: ft.Page):
    # --- CONFIGURAÇÕES GERAIS ---
    page.title = "TécRef - Sistema Profissional"
    page.window.width = 450
    page.window.height = 850
    page.theme_mode = ft.ThemeMode.LIGHT
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 0
    
    # --- CORES ---
    AZUL_MARINHO = "#1a365d"
    AZUL_CLARO = "#e0f2fe"
    VERDE_TEC = "#22c55e"
    BRANCO = "#ffffff"
    CINZA_BG = "#f9fafb"
    CINZA_ESCURO = "#475569"
    VERMELHO_ERRO = "#ef4444"

    # ==========================================================
    # 0. PREPARAÇÃO
    # ==========================================================
    tela_sistema = ft.Container(visible=True, expand=True)

    # ==========================================================
    # 1. IMAGENS
    # ==========================================================
    arquivo_logo = "logo_app.png"
    
    img_login = ft.Image(src=arquivo_logo, width=250, height=250, fit="contain")
    img_menu = ft.Image(src=arquivo_logo, width=150, height=150, fit="contain")
    
    img_login.error_content = ft.Column([
        ft.Icon(ft.Icons.IMAGE_NOT_SUPPORTED, size=50, color="red"),
        ft.Text("Logo não encontrada", color="red")
    ], alignment=ft.MainAxisAlignment.CENTER)

    
    # ==========================================================
    # 3. CONTEÚDO TÉCNICO COMPLETO (RESTAURADO)
    # ==========================================================
    universais = {
        "Compressor ronca e não parte": {"causa": "Capacitor esgotado, relé travado ou compressor gripado.", "solucao": "Testar capacitor, kit de partida e bobinas."},
        "Pingando água (Interna)": {"causa": "Dreno obstruído, sujeira na bandeja ou desnivelamento.", "solucao": "Desentupir dreno, higienizar bandeja e ajustar nível."},
        "Gelo na serpentina (Evap)": {"causa": "Filtros muito sujos, turbina lenta ou falta de gás.", "solucao": "Limpeza completa e verificar carga de fluido."},
        "Vazamento de fluido (Gás)": {"causa": "Flange mal feita, porca rachada ou vibração.", "solucao": "Refazer flanges, pressurizar com N2 e vácuo."},
        "Mau cheiro no ambiente": {"causa": "Acúmulo de fungos e bactérias.", "solucao": "Limpeza química com bactericida."},
        "Ruído excessivo (Cond)": {"causa": "Hélice desbalanceada ou tubulação vibrando.", "solucao": "Apertar parafusos e verificar calços."},
        "Disjuntor desarmando": {"causa": "Curto-circuito ou disjuntor fraco.", "solucao": "Revisar elétrica, amperagem e conexões."},
        "Vento fraco na interna": {"causa": "Turbina suja ou capacitor fraco.", "solucao": "Limpeza da turbina ou troca do capacitor."},
        "Unidade externa morta": {"causa": "Cabo rompido ou fusível queimado.", "solucao": "Testar continuidade e fusível da placa."},
    }
    especificos_conv = {
        "Ventilador ext. parado": {"causa": "Capacitor do ventilador fraco.", "solucao": "Substituir capacitor do motor ventilador."},
        "Contatora não atraca": {"causa": "Bobina queimada ou sem 220v.", "solucao": "Testar tensão A1 e A2."},
        "Gelo na linha fina": {"causa": "Obstrução ou falta de gás.", "solucao": "Trocar capilar/filtro ou completar carga."},
    }
    especificos_inv = {
        "Erro de Comunicação (E1/E5)": {"causa": "Cabo S ruim ou placas.", "solucao": "Verificar emendas e bornes."},
        "Compressor não parte (Inv)": {"causa": "IPM queimado ou pasta seca.", "solucao": "Testar IPM e renovar pasta térmica."},
        "Ventilador DC parado": {"causa": "Motor queimado ou falta de tensão.", "solucao": "Testar plugue do motor na placa."},
        "Válvula EEV travada": {"causa": "Bobina aberta ou corpo travado.", "solucao": "Medir resistência da bobina."},
        "Sensores (E2/E3/F1)": {"causa": "Sensor descalibrado.", "solucao": "Medir resistência ohmica."},
    }
    
    db_fluidos = {
        "R-410A": {"cor": "#F48FB1", "oleo": "Sintético", "a": 3.0, "b": 100, "trab": "100 - 140 PSI", "rep": "220 - 250 PSI"},
        "R-22":   {"cor": "#A5D6A7", "oleo": "Mineral",   "a": 1.8, "b": 58,  "trab": "60 - 75 PSI",   "rep": "150 - 160 PSI"},
        "R-32":   {"cor": "#EF9A9A", "oleo": "Sintético", "a": 3.1, "b": 105, "trab": "110 - 150 PSI", "rep": "240 - 270 PSI"},
        "R-134a": {"cor": "#90CAF9", "oleo": "Sintético", "a": 1.2, "b": 28,  "trab": "25 - 45 PSI",   "rep": "80 - 95 PSI"},
        "R-404A": {"cor": "#FFCC80", "oleo": "Sintético", "a": 2.2, "b": 72,  "trab": "65 - 90 PSI",   "rep": "180 - 210 PSI"},
        "R-600a": {"cor": "#FFFFFF", "oleo": "Mineral",   "a": 0.5, "b": -2,  "trab": "-2 a 5 PSI",    "rep": "40 - 55 PSI"},
    }

    # ==========================================================
    # 4. MÓDULOS (ABAS COMPLETAS)
    # ==========================================================

    # --- ABA 1: DIAGNÓSTICO TÉCNICO (RESTAURADO) ---
    dados_diag = {"lista": {}} 
    drop_diag = ft.Dropdown(label="Selecione o sintoma", bgcolor=BRANCO, width=380)
    txt_causa = ft.Text("", size=16, color="red", weight="bold")
    txt_solucao = ft.Text("", size=16, color="green", weight="bold")

    def atualizar_lista_diag(e):
        tipo = radio_maq.value
        nova_lista = universais.copy()
        if tipo == "CONV": nova_lista.update(especificos_conv)
        elif tipo == "INV": nova_lista.update(especificos_inv)
        
        dados_diag["lista"] = nova_lista
        drop_diag.options = [ft.dropdown.Option(text=k) for k in sorted(nova_lista.keys())]
        drop_diag.value = None
        txt_causa.value = ""
        txt_solucao.value = ""
        page.update()

    def analisar_diag(e):
        selecao = drop_diag.value
        lista_atual = dados_diag["lista"]
        if selecao and selecao in lista_atual:
            info = lista_atual[selecao]
            txt_causa.value = f"CAUSA: {info['causa']}"
            txt_solucao.value = f"SOLUÇÃO: {info['solucao']}"
            page.update()

    radio_maq = ft.RadioGroup(
        content=ft.Row([ft.Radio(value="CONV", label="Convencional"), ft.Radio(value="INV", label="Inverter")], alignment=ft.MainAxisAlignment.CENTER),
        value="CONV",
    )
    radio_maq.on_change = atualizar_lista_diag
    
    btn_analisar = ft.FilledButton("Analisar", bgcolor=AZUL_MARINHO, width=400, on_click=analisar_diag)

    conteudo_diag = ft.Column([
        ft.Text("Diagnóstico Técnico", size=22, weight="bold", color=AZUL_MARINHO),
        ft.Text("1. Tecnologia:", weight="bold"), radio_maq,
        ft.Text("2. Sintoma:", weight="bold"), drop_diag,
        btn_analisar,
        ft.Divider(),
        ft.Container(content=ft.Column([txt_causa, txt_solucao]), padding=15, bgcolor=CINZA_BG, border_radius=10)
    ], scroll=ft.ScrollMode.AUTO, visible=False)

    # --- ABA 2: BTU (RESTAURADO) ---
    tf_area = ft.TextField(label="Área (m²)", bgcolor=BRANCO, keyboard_type=ft.KeyboardType.NUMBER)
    tf_pessoas = ft.TextField(label="Pessoas", value="0", bgcolor=BRANCO, keyboard_type=ft.KeyboardType.NUMBER)
    tf_eletro = ft.TextField(label="Eletrônicos", value="0", bgcolor=BRANCO, keyboard_type=ft.KeyboardType.NUMBER)
    chk_sol = ft.Checkbox(label="Sol à tarde?")
    txt_btu = ft.Text("", size=20, weight="bold", color=AZUL_MARINHO)

    def calc_btu(e):
        try:
            a = float(tf_area.value.replace(",", ".")) if tf_area.value else 0
            p = float(tf_pessoas.value)
            e = float(tf_eletro.value)
            fator = 800 if chk_sol.value else 600
            total = (a * fator) + (p * 600) + (e * 600)
            txt_btu.value = f"Indicado: {total:.0f} BTUs"
            page.update()
        except: pass
    
    btn_btu = ft.FilledButton("Calcular", bgcolor=AZUL_MARINHO, width=400, on_click=calc_btu)

    conteudo_btu = ft.Column([
        ft.Text("Calculadora BTU", size=22, weight="bold", color=AZUL_MARINHO),
        tf_area, tf_pessoas, tf_eletro, chk_sol,
        btn_btu,
        ft.Divider(), txt_btu
    ], scroll=ft.ScrollMode.AUTO, visible=False)

    # --- ABA 3: ORÇAMENTO (RESTAURADO COMPLETO) ---
    lista_mat_orc = []
    
    tabela_orc = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Item")),
            ft.DataColumn(ft.Text("R$"), numeric=True),
            ft.DataColumn(ft.Text("Excluir")),
        ],
        rows=[]
    )

    dd_material = ft.Dropdown(label="Material", options=[
        ft.dropdown.Option("Tubulação Cobre 1/4"), ft.dropdown.Option("Tubulação Cobre 3/8"),
        ft.dropdown.Option("Tubulação Cobre 1/2"), ft.dropdown.Option("Isolante Térmico"),
        ft.dropdown.Option("Fita PVC"), ft.dropdown.Option("Cabo PP"),
        ft.dropdown.Option("Suporte"), ft.dropdown.Option("Gás (Kg)"),
    ], bgcolor=BRANCO, width=200)
    
    tf_preco = ft.TextField(label="R$", width=100, bgcolor=BRANCO, keyboard_type=ft.KeyboardType.NUMBER)
    tf_mo = ft.TextField(label="Mão Obra R$", value="0", bgcolor=BRANCO, keyboard_type=ft.KeyboardType.NUMBER)
    tf_km = ft.TextField(label="KM", value="0", bgcolor=BRANCO, keyboard_type=ft.KeyboardType.NUMBER)
    tf_lucro = ft.TextField(label="Margem %", value="30", bgcolor=BRANCO, keyboard_type=ft.KeyboardType.NUMBER)
    lbl_total = ft.Text("Total: R$ 0.00", size=24, weight="bold", color=VERDE_TEC)

    def renderizar_tabela():
        tabela_orc.rows.clear()
        for i, item in enumerate(lista_mat_orc):
            btn_del = ft.IconButton(
                icon=ft.Icons.DELETE, 
                icon_color=VERMELHO_ERRO, 
                data=i, 
                on_click=remover_item_orc
            )
            tabela_orc.rows.append(
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text(item.nome)),
                    ft.DataCell(ft.Text(f"{item.preco:.2f}")),
                    ft.DataCell(btn_del)
                ])
            )
        page.update()

    def remover_item_orc(e):
        index = e.control.data
        del lista_mat_orc[index]
        renderizar_tabela()
        calc_orc(None)

    def add_item_orc(e):
        if dd_material.value and tf_preco.value:
            try:
                val = float(tf_preco.value.replace(",", "."))
                lista_mat_orc.append(ItemMaterial(dd_material.value, val))
                renderizar_tabela()
                dd_material.value = None
                tf_preco.value = ""
                page.update()
            except: pass

    def calc_orc(e):
        try:
            soma = sum(i.preco for i in lista_mat_orc)
            mo = float(tf_mo.value.replace(",", "."))
            km = float(tf_km.value.replace(",", "."))
            lucro = float(tf_lucro.value.replace(",", ".")) / 100
            total = (soma + mo + (km * 6.50)) * (1 + lucro)
            lbl_total.value = f"Total: R$ {total:.2f}"
            page.update()
        except: pass

    def zap(e):
        try: page.clipboard = f"Orçamento: {lbl_total.value}"
        except: pass
        page.snack_bar = ft.SnackBar(ft.Text(f"Valor copiado: {lbl_total.value}"))
        page.snack_bar.open = True
        page.update()
    
    btn_add_orc = ft.IconButton(ft.Icons.ADD_CIRCLE, icon_color=AZUL_MARINHO, on_click=add_item_orc)
    btn_calc_orc = ft.FilledButton("Calcular", bgcolor=VERDE_TEC, width=400, on_click=calc_orc)
    btn_zap = ft.FilledButton("Copiar WhatsApp", bgcolor=AZUL_MARINHO, on_click=zap)

    conteudo_orc = ft.Column([
        ft.Text("Orçamento", size=22, weight="bold", color=AZUL_MARINHO),
        ft.Row([dd_material, tf_preco, btn_add_orc]),
        ft.Container(content=ft.Column([tabela_orc], scroll=ft.ScrollMode.AUTO), height=150, border=ft.border.all(1, "grey")),
        ft.Text("Custos"), ft.Row([tf_mo, tf_km]), tf_lucro,
        btn_calc_orc, ft.Divider(), lbl_total, btn_zap
    ], scroll=ft.ScrollMode.AUTO, visible=False)

    # --- ABA 4: FLUIDOS (RESTAURADO) ---
    txt_gas_titulo = ft.Text("Selecione o Gás", size=18, weight="bold", color=BRANCO)
    txt_oleo = ft.Text("Óleo: -", color=BRANCO)
    txt_faixa_trab = ft.Text("Trabalho: -", color=BRANCO, weight="bold")
    txt_faixa_rep = ft.Text("Repouso: -", color=BRANCO)
    
    card_botija = ft.Container(
        content=ft.Column([
            txt_gas_titulo,
            ft.Divider(color=BRANCO),
            txt_faixa_trab, txt_faixa_rep,
            ft.Divider(color=BRANCO),
            txt_oleo
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor="grey", padding=20, border_radius=15,
        shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.with_opacity(0.3, "black")),
        alignment=ft.Alignment(0,0)
    )

    tf_temp_busca = ft.TextField(label="Temp. Calculadora (°C)", bgcolor=BRANCO, keyboard_type=ft.KeyboardType.NUMBER, width=180)
    tabela_referencia = ft.DataTable(columns=[ft.DataColumn(ft.Text("Temp °C")), ft.DataColumn(ft.Text("PSI Calculado"), numeric=True)], rows=[])

    def calcular_pt(e):
        gas = dd_fluidos_busca.value
        try: temp = float(tf_temp_busca.value.replace(",", "."))
        except: temp = 0.0
            
        if gas and gas in db_fluidos:
            dados = db_fluidos[gas]
            txt_gas_titulo.value = f"Fluido {gas}"
            txt_oleo.value = f"Óleo: {dados['oleo']}"
            txt_faixa_trab.value = f"Trabalho: {dados['trab']}"
            txt_faixa_rep.value = f"Repouso: {dados['rep']}"
            card_botija.bgcolor = dados['cor']
            
            cor_texto = AZUL_MARINHO if gas == "R-600a" else BRANCO
            for t in [txt_gas_titulo, txt_oleo, txt_faixa_trab, txt_faixa_rep]: t.color = cor_texto
            
            tabela_referencia.rows.clear()
            for t in range(int(temp)-5, int(temp)+6, 2):
                p_ref = (t * dados['a']) + dados['b']
                if p_ref > 0:
                    tabela_referencia.rows.append(ft.DataRow(cells=[ft.DataCell(ft.Text(f"{t}°C")), ft.DataCell(ft.Text(f"{int(p_ref)} PSI"))]))
        page.update()

    dd_fluidos_busca = ft.Dropdown(label="Escolha o Gás", options=[ft.dropdown.Option(g) for g in db_fluidos.keys()], bgcolor=BRANCO, width=200)
    dd_fluidos_busca.on_change = calcular_pt
    
    tf_temp_busca.on_submit = calcular_pt
    btn_calc_fluidos = ft.FilledButton("Calcular Tabela P-T", bgcolor=AZUL_MARINHO, width=400, on_click=calcular_pt)

    conteudo_fluidos = ft.Column([
        ft.Text("Central de Fluidos", size=22, weight="bold", color=AZUL_MARINHO),
        dd_fluidos_busca, ft.Container(height=10),
        card_botija, ft.Divider(),
        ft.Text("Calculadora de Temperatura:", weight="bold"),
        tf_temp_busca, btn_calc_fluidos,
        ft.Container(content=ft.Column([tabela_referencia], scroll=ft.ScrollMode.AUTO), height=200, border=ft.border.all(1, "grey"))
    ], scroll=ft.ScrollMode.AUTO, visible=False)

    # --- ABA 5: ELÉTRICA (RESTAURADO COMPLETO) ---
    dd_btu_ele = ft.Dropdown(
        label="Potência Unitária (BTU)",
        options=[
            ft.dropdown.Option("9000"), ft.dropdown.Option("12000"),
            ft.dropdown.Option("18000"), ft.dropdown.Option("24000"),
            ft.dropdown.Option("30000"), ft.dropdown.Option("36000"),
            ft.dropdown.Option("48000"), ft.dropdown.Option("60000")
        ], bgcolor=BRANCO, width=250
    )
    
    radio_tensao = ft.RadioGroup(
        content=ft.Row([ft.Radio(value="220", label="220V"), ft.Radio(value="127", label="127V")]),
        value="220"
    )

    txt_qtd_maquinas = ft.Text("1", size=20, weight="bold", color=AZUL_MARINHO)
    
    def mudar_qtd(e, delta):
        atual = int(txt_qtd_maquinas.value)
        novo = max(1, min(10, atual + delta))
        txt_qtd_maquinas.value = str(novo)
        page.update()

    btn_menos = ft.IconButton(ft.Icons.REMOVE_CIRCLE, icon_color="red", on_click=lambda e: mudar_qtd(e, -1))
    btn_mais = ft.IconButton(ft.Icons.ADD_CIRCLE, icon_color="green", on_click=lambda e: mudar_qtd(e, 1))

    txt_res_fio = ft.Text("- mm²", size=22, weight="bold", color=AZUL_MARINHO)
    txt_res_disj = ft.Text("- A", size=22, weight="bold", color=AZUL_MARINHO)
    txt_info_total = ft.Text("Carga Total: - A", size=16, weight="bold")
    txt_res_watts = ft.Text("Potência Elétrica: - W", size=16, color="grey")
    txt_protecao_extra = ft.Text("Proteção: IDR + DPS Obrigatórios", size=14, color="red")

    def calcular_eletrica(e):
        if not dd_btu_ele.value: return
        btu = int(dd_btu_ele.value)
        tensao = int(radio_tensao.value)
        qtd = int(txt_qtd_maquinas.value)
        
        mapa_amp = {9000: 4.5, 12000: 5.5, 18000: 8.5, 24000: 11.0, 30000: 14.0, 36000: 17.0, 48000: 22.0, 60000: 27.0}
        amp_unitaria = mapa_amp.get(btu, 0)
        if tensao == 127: amp_unitaria *= 1.9
            
        amp_total = amp_unitaria * qtd
        watts_total = amp_total * tensao
        amp_projeto = amp_total * 1.25
        
        if amp_projeto <= 15: bitola = "2.5 mm²"
        elif amp_projeto <= 21: bitola = "4.0 mm²"
        elif amp_projeto <= 28: bitola = "6.0 mm²"
        elif amp_projeto <= 36: bitola = "10.0 mm²"
        elif amp_projeto <= 50: bitola = "16.0 mm²"
        else: bitola = "Consulte Eng. (Trifásico)"

        if amp_projeto <= 10: disj = "10 A"
        elif amp_projeto <= 16: disj = "16 A"
        elif amp_projeto <= 20: disj = "20 A"
        elif amp_projeto <= 25: disj = "25 A"
        elif amp_projeto <= 32: disj = "32 A"
        elif amp_projeto <= 40: disj = "40 A"
        elif amp_projeto <= 50: disj = "50 A"
        elif amp_projeto <= 63: disj = "63 A"
        else: disj = "Industrial"

        dps = "DPS 20kA (mín)"
        idr = f"IDR {disj} 30mA"

        txt_res_fio.value = f"Cabo Tronco: {bitola}"
        txt_res_disj.value = f"Disjuntor Geral: {disj}"
        txt_info_total.value = f"Corrente Total: {amp_total:.1f} A"
        txt_res_watts.value = f"Potência Elétrica Total: ~{int(watts_total)} W"
        txt_protecao_extra.value = f"Segurança:\n• {dps}\n• {idr}"
        page.update()

    btn_calc_ele = ft.FilledButton("Dimensionar Circuito", bgcolor=AZUL_MARINHO, width=400, on_click=calcular_eletrica)

    card_ele = ft.Container(
        content=ft.Column([
            ft.Row([ft.Icon(ft.Icons.FLASH_ON, color="orange"), ft.Text("Projeto Elétrico", weight="bold", size=18)]),
            ft.Divider(),
            ft.Text("Fiação Principal (Tronco):"), txt_res_fio,
            ft.Container(height=10),
            ft.Text("Proteção (Disjuntor):"), txt_res_disj,
            ft.Divider(),
            txt_info_total, txt_res_watts,
            ft.Container(height=10),
            ft.Container(content=txt_protecao_extra, bgcolor="#ffebee", padding=10, border_radius=5)
        ]), padding=20, bgcolor="#FFF3E0", border_radius=10, border=ft.border.all(1, "orange")
    )

    conteudo_eletrica = ft.Column([
        ft.Text("Dimensionamento de Circuito", size=22, weight="bold", color=AZUL_MARINHO),
        ft.Text("1. Dados da Máquina:", weight="bold"), dd_btu_ele,
        ft.Text("Tensão:", weight="bold"), radio_tensao,
        ft.Divider(),
        ft.Text("2. Quantidade no Circuito:", weight="bold"),
        ft.Row([btn_menos, txt_qtd_maquinas, btn_mais], alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(height=10), btn_calc_ele,
        ft.Container(height=20), card_ele
    ], scroll=ft.ScrollMode.AUTO, visible=False)

    # ==========================================================
    # --- NOVO MÓDULO: CONVERSOR AVANÇADO (INVERTER & MELHORADO) ---
    # ==========================================================
    
    # 1. Componentes de PRESSÃO
    dd_press_de = ft.Dropdown(label="De", options=[ft.dropdown.Option("PSI"), ft.dropdown.Option("Bar"), ft.dropdown.Option("KPa"), ft.dropdown.Option("MPa"), ft.dropdown.Option("Kgf/cm²")], bgcolor=BRANCO, width=130, value="PSI")
    dd_press_para = ft.Dropdown(label="Para", options=[ft.dropdown.Option("PSI"), ft.dropdown.Option("Bar"), ft.dropdown.Option("KPa"), ft.dropdown.Option("MPa"), ft.dropdown.Option("Kgf/cm²")], bgcolor=BRANCO, width=130, value="Bar")
    tf_press_val = ft.TextField(label="Valor", bgcolor=BRANCO, width=130, keyboard_type=ft.KeyboardType.NUMBER)
    txt_res_press = ft.Text("Resultado: -", weight="bold", size=16, color=AZUL_MARINHO)

    def inverter_pressao(e):
        temp = dd_press_de.value
        dd_press_de.value = dd_press_para.value
        dd_press_para.value = temp
        page.update()

    def converter_pressao(e):
        try:
            val = float(tf_press_val.value.replace(",", "."))
            de, para = dd_press_de.value, dd_press_para.value
            
            fator_para_psi = {"PSI":1, "Bar":14.5038, "KPa":0.145038, "MPa":145.038, "Kgf/cm²":14.2233}
            em_psi = val * fator_para_psi[de]
            res = em_psi / fator_para_psi[para]
            txt_res_press.value = f"Resultado: {res:.4f} {para}"
            page.update()
        except:
            txt_res_press.value = "Erro no valor"
            page.update()

    # 2. Componentes de POTÊNCIA TÉRMICA
    dd_pot_de = ft.Dropdown(label="De", options=[ft.dropdown.Option("BTU/h"), ft.dropdown.Option("TR"), ft.dropdown.Option("Watts"), ft.dropdown.Option("Kcal/h")], bgcolor=BRANCO, width=130, value="BTU/h")
    dd_pot_para = ft.Dropdown(label="Para", options=[ft.dropdown.Option("BTU/h"), ft.dropdown.Option("TR"), ft.dropdown.Option("Watts"), ft.dropdown.Option("Kcal/h")], bgcolor=BRANCO, width=130, value="Watts")
    tf_pot_val = ft.TextField(label="Valor", bgcolor=BRANCO, width=130, keyboard_type=ft.KeyboardType.NUMBER)
    txt_res_pot = ft.Text("Resultado: -", weight="bold", size=16, color=VERDE_TEC)

    def inverter_potencia(e):
        temp = dd_pot_de.value
        dd_pot_de.value = dd_pot_para.value
        dd_pot_para.value = temp
        page.update()

    def converter_potencia(e):
        try:
            val = float(tf_pot_val.value.replace(",", "."))
            de, para = dd_pot_de.value, dd_pot_para.value
            
            fator_para_btu = {"BTU/h":1, "TR":12000, "Watts":3.412, "Kcal/h":3.968}
            em_btu = val * fator_para_btu[de]
            res = em_btu / fator_para_btu[para]
            txt_res_pot.value = f"Resultado: {res:.2f} {para}"
            page.update()
        except: pass

    # 3. Componentes de TEMPERATURA
    dd_temp_de = ft.Dropdown(label="De", options=[ft.dropdown.Option("Celsius"), ft.dropdown.Option("Fahrenheit"), ft.dropdown.Option("Kelvin")], bgcolor=BRANCO, width=130, value="Celsius")
    dd_temp_para = ft.Dropdown(label="Para", options=[ft.dropdown.Option("Celsius"), ft.dropdown.Option("Fahrenheit"), ft.dropdown.Option("Kelvin")], bgcolor=BRANCO, width=130, value="Fahrenheit")
    tf_temp_val = ft.TextField(label="Valor", bgcolor=BRANCO, width=130, keyboard_type=ft.KeyboardType.NUMBER)
    txt_res_temp = ft.Text("Resultado: -", weight="bold", size=16, color="orange")

    def inverter_temp(e):
        temp = dd_temp_de.value
        dd_temp_de.value = dd_temp_para.value
        dd_temp_para.value = temp
        page.update()

    def converter_temp(e):
        try:
            val = float(tf_temp_val.value.replace(",", "."))
            de, para = dd_temp_de.value, dd_temp_para.value
            
            # 1. Tudo para Celsius
            if de == "Fahrenheit": c = (val - 32) / 1.8
            elif de == "Kelvin": c = val - 273.15
            else: c = val
            
            # 2. De Celsius para Destino
            if para == "Fahrenheit": res = (c * 1.8) + 32
            elif para == "Kelvin": res = c + 273.15
            else: res = c
            
            txt_res_temp.value = f"Resultado: {res:.1f} {para}"
            page.update()
        except: pass

    conteudo_conversor = ft.Column([
        ft.Text("Conversor Avançado", size=24, weight="bold", color=AZUL_MARINHO),
        
        ft.Container(height=10),
        ft.Text("1. Pressão (Fluido)", weight="bold"),
        ft.Row([dd_press_de, ft.IconButton(ft.Icons.SWAP_HORIZ, on_click=inverter_pressao), dd_press_para], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([tf_press_val, ft.ElevatedButton("Conv", on_click=converter_pressao)], alignment=ft.MainAxisAlignment.CENTER),
        txt_res_press,
        
        ft.Divider(),
        ft.Text("2. Potência Térmica", weight="bold"),
        ft.Row([dd_pot_de, ft.IconButton(ft.Icons.SWAP_HORIZ, on_click=inverter_potencia), dd_pot_para], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([tf_pot_val, ft.ElevatedButton("Conv", on_click=converter_potencia)], alignment=ft.MainAxisAlignment.CENTER),
        txt_res_pot,

        ft.Divider(),
        ft.Text("3. Temperatura", weight="bold"),
        ft.Row([dd_temp_de, ft.IconButton(ft.Icons.SWAP_HORIZ, on_click=inverter_temp), dd_temp_para], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([tf_temp_val, ft.ElevatedButton("Conv", on_click=converter_temp)], alignment=ft.MainAxisAlignment.CENTER),
        txt_res_temp,

    ], scroll=ft.ScrollMode.AUTO, visible=False)

    # ==========================================================
    # --- BUSCA TÉCNICA (REFORÇADA) ---
    # ==========================================================
    pop_vacuo = """PROCEDIMENTO DE VÁCUO:
1. Conecte a mangueira de serviço (Amarela) na Bomba.
2. Conecte a azul na válvula de serviço.
3. Ligue a bomba e abra o registro.
4. ALVO: 500 Mícrons (Use vacuômetro).
5. Teste de Estanqueidade: Feche, desligue e aguarde 15 min."""

    pop_recolhimento = """RECOLHIMENTO DE GÁS:
1. Ligue em modo FRIO (COOL).
2. Feche a válvula de ALTA (fina).
3. Quando a pressão cair a 0 PSI, feche a BAIXA (grossa).
4. Desligue IMEDIATAMENTE."""

    pop_superaquecimento = """CÁLCULO SUPERAQUECIMENTO (SA):
Fórmula: SA = T_tubo - T_sat
1. Converta Pressão -> Temp Saturação (T_sat).
2. Meça temperatura do tubo de sucção (T_tubo).
Ideal: 4K a 7K."""

    # Dicionário de Erros (Expandido)
    db_erros_detalhado = {
        "Springer Midea": "MIDEA:\n• E1: Comunicação.\n• E3: Ventilador Int.\n• EC: Vazamento.\n• P0: IPM.\n• P4: Drive Comp.",
        "LG": "LG:\n• CH05: Comunicação.\n• CH10: Vent. Travado.\n• CH21: IPM Curto.\n• CH23: Tensão Baixa.\n• CH26: Comp Travado.",
        "Samsung": "SAMSUNG:\n• E101: Comunicação.\n• E464: IPM Alta Corr.\n• E221: Sensor Ext.\n• E461: Partida Comp.",
        "Gree": "GREE:\n• H6: Vent. Int.\n• E6: Comunicação.\n• F0: Vazamento.\n• H3: Sobrecarga.",
        "Daikin": "DAIKIN:\n• U4: Comunicação.\n• L5: Inverter.\n• A5: Alta Pressão.\n• E7: Motor Ext.",
        "Elgin": "ELGIN:\n• E1: Sensor Amb.\n• E3: Sensor Serp.\n• F0: Gás.\n• P0: Corrente.",
        "Fujitsu": "FUJITSU:\n• 2x: Sensor.\n• 5x: Com.\n• 10x: Vent DC.",
        "Consul": "CONSUL:\n• 2x: Sensor.\n• 5x: Gás.\n• 6x: Motor.",
        "Electrolux": "ELECTROLUX:\n• E1: Alta Pressão.\n• E3: Baixa Pressão.\n• H6: Motor.",
        "Philco": "PHILCO:\n• E1: Sensor Amb.\n• E2: Sensor Tubo.\n• E4: Comp.",
        "Carrier": "CARRIER:\n• Padrão Midea (E1, EC, E3, P0).",
        "Hitachi": "HITACHI:\n• 01: Unidade Int.\n• 02: Unidade Ext.",
        "TCL": "TCL:\n• E0: Com.\n• E6: Vent.\n• EA: Sensor Ext."
    }

    # Dropdowns da Busca Técnica
    dd_marca_topico = ft.Dropdown(
        label="1. Marca",
        options=[ft.dropdown.Option(m) for m in sorted(db_erros_detalhado.keys())],
        bgcolor=BRANCO, width=300
    )
    
    tf_modelo_opcional = ft.TextField(label="Modelo (Opcional - Online)", bgcolor=BRANCO, width=300)

    dd_assunto_topico = ft.Dropdown(
        label="2. Tópico",
        options=[
            ft.dropdown.Option("Códigos de Erro (Lista Completa)"),
            ft.dropdown.Option("Procedimento de Vácuo"),
            ft.dropdown.Option("Recolhimento de Gás"),
            ft.dropdown.Option("Cálculo Superaquecimento"),
            ft.dropdown.Option("Buscar Manual PDF (Online)"),
        ],
        bgcolor=BRANCO, width=300
    )
    
    txt_resultado_offline = ft.Text("Selecione para visualizar.", size=15, color=AZUL_MARINHO, selectable=True)
    
    container_resultado = ft.Container(
        content=ft.Column([txt_resultado_offline], scroll=ft.ScrollMode.ALWAYS),
        padding=15, bgcolor="#f0f9ff", border_radius=10, border=ft.border.all(1, AZUL_MARINHO),
        height=300, visible=False
    )

    def buscar_informacao(e):
        if not dd_marca_topico.value or not dd_assunto_topico.value: return
        t, m = dd_assunto_topico.value, dd_marca_topico.value
        modelo = tf_modelo_opcional.value or ""
        txt = ""
        
        if t == "Procedimento de Vácuo": txt = pop_vacuo
        elif t == "Recolhimento de Gás": txt = pop_recolhimento
        elif t == "Cálculo Superaquecimento": txt = pop_superaquecimento
        elif t == "Códigos de Erro (Lista Completa)":
            txt = db_erros_detalhado.get(m, "Sem dados offline.")
        elif t == "Buscar Manual PDF (Online)":
            termo = f"{m} {modelo} ar condicionado manual pdf"
            webbrowser.open_new_tab(f"https://www.google.com/search?q={urllib.parse.quote(termo)}")
            txt = f"Buscando online: {termo}..."

        txt_resultado_offline.value = txt
        container_resultado.visible = True
        page.update()

    btn_buscar_topico = ft.FilledButton("BUSCAR DADOS", width=300, style=ft.ButtonStyle(bgcolor=AZUL_MARINHO), on_click=buscar_informacao)

    conteudo_manuais = ft.Column([
        ft.Text("Busca Técnica Reforçada", size=22, weight="bold", color=AZUL_MARINHO),
        dd_marca_topico, tf_modelo_opcional, dd_assunto_topico,
        btn_buscar_topico,
        ft.Divider(), container_resultado
    ], scroll=ft.ScrollMode.AUTO, visible=False)

    # ==========================================================
    # --- TELA HOME (DASHBOARD PREMIUM) ---
    # ==========================================================
    def trocar_tela(e, i):
        conteudo_diag.visible = (i == 0)
        conteudo_btu.visible = (i == 1)
        conteudo_orc.visible = (i == 2)
        conteudo_fluidos.visible = (i == 3)
        conteudo_eletrica.visible = (i == 4)
        conteudo_conversor.visible = (i == 5)
        conteudo_manuais.visible = (i == 6)
        conteudo_home.visible = (i == -1)
        menu_lateral.visible = False
        page.update()

    def btn_home(icon, text, idx, color):
        return ft.Container(
            content=ft.Column([
                ft.Icon(icon, color=BRANCO, size=30),
                ft.Text(text, color=BRANCO, weight="bold", size=12, text_align="center")
            ], alignment="center", spacing=5),
            bgcolor=color, border_radius=15, padding=15,
            shadow=ft.BoxShadow(blur_radius=5, color=ft.Colors.with_opacity(0.3, "black")),
            on_click=lambda e: trocar_tela(e, idx)
        )

    # Banner de Boas Vindas
    banner_home = ft.Container(
        content=ft.Row([
            ft.Icon(ft.Icons.PERSON_PIN, size=50, color=BRANCO),
            ft.Column([
                ft.Text("Olá, Refrigerista!", size=20, weight="bold", color=BRANCO),
                ft.Text("TécRef - Técnologia em Refrigeração", size=18, color="#90caf9")
            ], alignment="center")
        ], alignment="center"),
        bgcolor=AZUL_MARINHO, padding=20, border_radius=15,
        margin=ft.margin.only(bottom=20)
    )

    grid_home = ft.GridView(
        expand=1, runs_count=2, max_extent=200, child_aspect_ratio=1.3, spacing=15, run_spacing=15,
        controls=[ 
            btn_home(ft.Icons.BUILD, "Diagnóstico", 0, AZUL_MARINHO),
            btn_home(ft.Icons.CALCULATE, "Calc. BTU", 1, VERDE_TEC),
            btn_home(ft.Icons.MONETIZATION_ON, "Orçamento", 2, CINZA_ESCURO),
            btn_home(ft.Icons.WATER_DROP, "Fluidos", 3, "#E91E63"),
            btn_home(ft.Icons.FLASH_ON, "Elétrica", 4, "#FF9800"),
            btn_home(ft.Icons.SWAP_HORIZ, "Conversor", 5, "#9C27B0"),
            btn_home(ft.Icons.SEARCH, "Busca Téc.", 6, "#607D8B"),
        ]
    )

    conteudo_home = ft.Column([
        banner_home,
        ft.Text("Acesso Rápido", weight="bold", size=16, color=AZUL_MARINHO),
        ft.Container(content=grid_home, expand=True)
    ], expand=True, visible=True)
    
    # --- MENU LATERAL (COMPLETO) ---
    def toggle_menu(e):
        menu_lateral.visible = not menu_lateral.visible
        page.update()
    
    menu_lateral = ft.Container(
        width=250, bgcolor="#f0f9ff", padding=10, visible=False,
        border=ft.Border(right=ft.BorderSide(1, AZUL_MARINHO)),
        content=ft.Column([
            ft.Row([ft.IconButton(ft.Icons.CLOSE, on_click=toggle_menu)], alignment="end"),
            img_menu,
            ft.Divider(),
            ft.ListTile(leading=ft.Icon(ft.Icons.HOME, color=AZUL_MARINHO), title=ft.Text("Início"), on_click=lambda e: trocar_tela(e, -1)),
            ft.ListTile(leading=ft.Icon(ft.Icons.BUILD, color=AZUL_MARINHO), title=ft.Text("Diagnóstico"), on_click=lambda e: trocar_tela(e, 0)),
            ft.ListTile(leading=ft.Icon(ft.Icons.CALCULATE, color=AZUL_MARINHO), title=ft.Text("Cálculo BTU"), on_click=lambda e: trocar_tela(e, 1)),
            ft.ListTile(leading=ft.Icon(ft.Icons.MONETIZATION_ON, color=AZUL_MARINHO), title=ft.Text("Orçamento"), on_click=lambda e: trocar_tela(e, 2)),
            ft.ListTile(leading=ft.Icon(ft.Icons.WATER_DROP, color=AZUL_MARINHO), title=ft.Text("Fluidos"), on_click=lambda e: trocar_tela(e, 3)),
            ft.ListTile(leading=ft.Icon(ft.Icons.FLASH_ON, color=AZUL_MARINHO), title=ft.Text("Elétrica"), on_click=lambda e: trocar_tela(e, 4)),
            ft.ListTile(leading=ft.Icon(ft.Icons.SWAP_HORIZ, color=AZUL_MARINHO), title=ft.Text("Conversor"), on_click=lambda e: trocar_tela(e, 5)),
            ft.ListTile(leading=ft.Icon(ft.Icons.SEARCH, color=AZUL_MARINHO), title=ft.Text("Busca Técnica"), on_click=lambda e: trocar_tela(e, 6)),
        ], scroll=ft.ScrollMode.AUTO)
    )

    header = ft.Container(
        content=ft.Row([
            ft.IconButton(ft.Icons.MENU, icon_color=BRANCO, on_click=toggle_menu),
            ft.Text("TécRef", size=20, weight="bold", color=BRANCO),
            ft.Container(width=40)
        ], alignment="spaceBetween"),
        bgcolor=AZUL_MARINHO, padding=10
    )
    
    # MONTAGEM FINAL
    # Inicializa as listas de diagnósticos automaticamente
    atualizar_lista_diag(None)

    # Inicializa as listas de diagnósticos
    atualizar_lista_diag(None)

        # MONTAGEM FINAL
    layout_sistema = ft.Stack([
            ft.Column([
                header,
                ft.Container(content=ft.Stack([
                    conteudo_home, conteudo_manuais, conteudo_diag, conteudo_orc,
                    conteudo_fluidos, conteudo_eletrica, conteudo_conversor, conteudo_btu
                ]), padding=20, expand=True)
            ], expand=True),
            menu_lateral
        ], expand=True)
        
    tela_sistema.content = layout_sistema
    page.add(tela_sistema)
    # FORÇA O INÍCIO NA HOME
    trocar_tela(None, -1) 
    page.update()

if __name__ == "__main__":
    # O Flet procura automaticamente uma pasta "assets" ao lado do main.py
    # view=ft.AppView.WEB_BROWSER diz para abrir no Chrome/Edge/Firefox
    # O segredo é o host="0.0.0.0"
    ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=8550, host="0.0.0.0")