"""Nomes em português no formato snake_case para o catálogo e as peças do cenário (pedido do David, 26/11/2026).
Os nomes internos do catálogo NÃO mudam: as regras do jogo (porta, parede, brilho de tela) leem o nome interno.
O editor mostra o apelido e dá esse apelido às peças novas; as peças que já estão no escritório ganham o nome novo
ao abrir o editor (o que vale depois é o que David salvar).
uso: python nomes_snake.py nomes2.json saida.json   (nomes2.json = lista tirada do editor aberto)"""
import json, re, sys, unicodedata

# nomes em inglês (ou técnicos) -> português snake_case
TRAD = {
 'benchCushionLow': 'banco_estofado_baixo', 'bookcaseClosed': 'estante_fechada', 'bookcaseClosedDoors': 'estante_com_portas',
 'bookcaseClosedWide': 'estante_fechada_larga', 'bookcaseOpen': 'estante_aberta', 'bookcaseOpenLow': 'estante_aberta_baixa',
 'books': 'livros', 'cabinetTelevisionDoors': 'rack_tv_com_portas', 'cardboardBoxClosed': 'caixa_papelao_fechada',
 'cardboardBoxOpen': 'caixa_papelao_aberta', 'chairCushion': 'cadeira_estofada', 'chairDesk': 'cadeira_de_mesa',
 'chairModernCushion': 'cadeira_moderna_estofada', 'chairModernFrameCushion': 'cadeira_moderna_armacao',
 'chairRounded': 'cadeira_arredondada', 'coatRackStanding': 'cabideiro_de_pe', 'computerKeyboard': 'teclado',
 'computerMouse': 'mouse', 'computerScreen': 'monitor', 'desk': 'mesa_de_trabalho', 'deskCorner': 'mesa_de_canto',
 'kitchenBar': 'balcao_cozinha', 'kitchenCabinet': 'armario_cozinha', 'kitchenCabinetDrawer': 'armario_cozinha_gavetas',
 'kitchenCoffeeMachine': 'cafeteira_cozinha', 'kitchenFridge': 'geladeira', 'kitchenMicrowave': 'microondas',
 'kitchenSink': 'pia_cozinha', 'lampRoundTable': 'abajur_redondo', 'lampSquareFloor': 'luminaria_piso_quadrada',
 'lampSquareTable': 'abajur_quadrado', 'laptop': 'notebook', 'loungeChairRelax': 'poltrona_relax',
 'loungeDesignSofa': 'sofa_design', 'loungeSofa': 'sofa', 'plantSmall1': 'planta_pequena_a', 'plantSmall2': 'planta_pequena_b',
 'plantSmall3': 'planta_pequena_c', 'Planta_pontuda': 'planta_pontuda', 'sideTable': 'mesa_lateral',
 'sideTableDrawers': 'mesa_lateral_gavetas', 'table': 'mesa', 'tableCoffee': 'mesa_de_centro',
 'tableCoffeeGlass': 'mesa_de_centro_vidro', 'tableRound': 'mesa_redonda', 'televisionModern': 'tv_moderna',
 'toaster': 'torradeira', 'toilet': 'vaso_sanitario', 'Lixeira_a': 'lixeira_a', 'armchair': 'poltrona',
 'armchair_pillows': 'poltrona_almofadas', 'bed_double_A': 'cama_casal_a', 'bed_double_B': 'cama_casal_b',
 'bed_single_A': 'cama_solteiro_a', 'bed_single_B': 'cama_solteiro_b', 'Livros_empilhados_A': 'livros_empilhados_a',
 'Livro_unico': 'livro_unico', 'cabinet_medium': 'armario_medio', 'cabinet_medium_decorated': 'armario_medio_decorado',
 'cabinet_small': 'armario_pequeno', 'cabinet_small_decorated': 'armario_pequeno_decorado', 'cactus_medium_A': 'cacto_medio_a',
 'cactus_medium_B': 'cacto_medio_b', 'cactus_small_A': 'cacto_pequeno_a', 'cactus_small_B': 'cacto_pequeno_b',
 'chair_A': 'cadeira_a', 'chair_A_wood': 'cadeira_madeira_a', 'chair_B': 'cadeira_b', 'chair_B_wood': 'cadeira_madeira_b',
 'chair_C': 'cadeira_c', 'chair_stool': 'banqueta', 'chair_stool_wood': 'banqueta_madeira_clara', 'couch': 'sofa_simples',
 'couch_pillows': 'sofa_almofadas', 'lamp_standing': 'luminaria_de_pe', 'lamp_table': 'abajur',
 'pictureframe_large_A': 'quadro_grande_a', 'pictureframe_large_B': 'quadro_grande_b', 'pictureframe_medium': 'quadro_medio',
 'pictureframe_small_A': 'quadro_pequeno_a', 'pictureframe_small_B': 'quadro_pequeno_b', 'pictureframe_small_C': 'quadro_pequeno_c',
 'pictureframe_standing_A': 'porta_retrato_a', 'pictureframe_standing_B': 'porta_retrato_b', 'pillow_A': 'almofada_a',
 'pillow_B': 'almofada_b', 'rug_oval_A': 'tapete_oval_a', 'rug_oval_B': 'tapete_oval_b', 'rug_rectangle_A': 'tapete_retangular_a',
 'rug_rectangle_B': 'tapete_retangular_b', 'rug_rectangle_stripes_A': 'tapete_listrado_a', 'rug_rectangle_stripes_B': 'tapete_listrado_b',
 'shelf_A_big': 'prateleira_a_grande', 'shelf_A_small': 'prateleira_a_pequena', 'shelf_B_large': 'prateleira_b_grande',
 'shelf_B_large_decorated': 'prateleira_b_grande_decorada', 'shelf_B_small': 'prateleira_b_pequena',
 'shelf_B_small_decorated': 'prateleira_b_pequena_decorada', 'table_low': 'mesa_baixa', 'table_medium': 'mesa_media',
 'table_medium_long': 'mesa_media_comprida', 'table_small': 'mesa_pequena',
 'Ceiling_Lamp_1': 'luminaria_teto_1', 'Ceiling_Lamp_1_A': 'luminaria_teto_1_a', 'Ceiling_Lamp_1_B': 'luminaria_teto_1_b',
 'Ceiling_Lamp_2': 'luminaria_teto_2', 'Ceiling_Lamp_3': 'luminaria_teto_3', 'Ceiling_Lamp_4': 'luminaria_teto_4',
 'Chair_1': 'cadeira_1', 'Chair_2': 'cadeira_2', 'Chair_3': 'cadeira_3', 'Chair_Base': 'cadeira_base', 'Chair_Body': 'cadeira_corpo',
 'Chair_Body_Ac': 'cadeira_corpo_detalhe', 'Chair_Wheel': 'cadeira_rodinha', 'Coffee_Table': 'mesa_de_centro_madeira',
 'Counter_1': 'balcao_1', 'Counter_1_Ac': 'balcao_1_detalhe', 'Counter_2_A': 'balcao_2_a', 'Counter_2_B': 'balcao_2_b',
 'Counter_2_C': 'balcao_2_c', 'Counter_3_A': 'balcao_3_a', 'Counter_3_B': 'balcao_3_b', 'Counter_3_C': 'balcao_3_c',
 'Counter_Door_1': 'balcao_porta_1', 'Desk': 'mesa_escritorio', 'Desk_2': 'mesa_escritorio_2', 'Desk_Ac': 'mesa_escritorio_detalhe',
 'Desk_Separator': 'divisoria_de_mesa', 'Door_Ac_A': 'porta_detalhe_a', 'Door_Ac_B': 'porta_detalhe_b', 'Drawer_1': 'gaveteiro_1',
 'Drawer_Gavetas': 'gaveteiro_gavetas', 'Drawer_Portas': 'gaveteiro_portas', 'Floor': 'piso', 'Ladder': 'escada_de_mao',
 'Laptop_A_Base': 'notebook_base', 'Laptop_A_Screen': 'notebook_tela', 'Modern_Shelves': 'estante_moderna',
 'Modern_Shelves_2': 'estante_moderna_2', 'Modern_Shelves_3': 'estante_moderna_3', 'Notepad': 'bloco_de_notas',
 'Painting': 'quadro', 'Painting_Photo': 'quadro_foto', 'Painting_Small': 'quadro_pequeno', 'Pc_Case': 'gabinete_pc',
 'Pc_Keyboard': 'teclado_pc', 'Pc_Monitor': 'monitor_pc', 'Pc_Mouse': 'mouse_pc', 'Pc_Mouse_Pad': 'mousepad_pc', 'Plate': 'prato',
 'Shelves': 'prateleiras', 'Donuts': 'rosquinhas', 'Donut_mordido(alt)': 'rosquinha_mordida', 'Sofa_1': 'sofa_1',
 'Sofa_1_Alt': 'sofa_1_variacao', 'Sofa_2': 'sofa_2', 'Sofa_2_Alt': 'sofa_2_variacao', 'Sofa_3': 'sofa_3', 'Sofa_4': 'sofa_4',
 'Sticky_Note': 'post_it', 'Table': 'mesa_simples', 'Table_Lamp_1': 'abajur_1', 'Table_Lamp_1_Ac': 'abajur_1_detalhe',
 'Tv': 'tv', 'Vent': 'grade_ventilacao', 'Wall_Standard': 'parede_padrao', 'Wall_Standard_Column': 'parede_coluna',
 'Wall_Standard_Door': 'parede_com_porta', 'Adjustable Desk': 'mesa_regulavel', 'Air Vent': 'saida_de_ar',
 'Analog clock': 'relogio_analogico', 'Papel_higienico_A': 'papel_higienico_a', 'Binder': 'fichario', 'Bins': 'lixeiras',
 'Blank Picture Frame': 'moldura_vazia', 'Book Stack': 'pilha_de_livros', 'Maleta': 'maleta', 'CCTV Camera': 'camera_seguranca',
 'Cabinet Bed Drawer Tabl': 'criado_mudo_gaveta', 'Cabinet': 'armario', 'Calendar': 'calendario', 'Cardboard Box': 'caixa_papelao',
 'Cardboard Boxes': 'caixas_papelao', 'Ceiling Fan': 'ventilador_teto', 'Ceiling Light': 'luz_teto', 'Chair': 'cadeira',
 'Coat rack': 'cabideiro', 'Coffee Table': 'mesa_de_centro', 'Coffee cup': 'xicara_de_cafe', 'Computer Screen': 'tela_computador',
 'Computer mouse': 'mouse_computador', 'Computer': 'computador', 'Couch Medium': 'sofa_medio', 'Couch Small': 'sofa_pequeno',
 'Couch | Wide': 'sofa_largo', 'Crushed Soda Can': 'lata_amassada', 'Cup': 'copo', 'Curtains Double': 'cortina_dupla',
 'Cushions': 'almofadas', 'Dartboard': 'alvo_dardos', 'Darts': 'dardos', 'Desk Toy': 'brinquedo_de_mesa',
 'Dual Monitors on sit-stand arm': 'dois_monitores_com_braco', 'Electrical outlet': 'tomada_eletrica', 'File Cabinet': 'arquivo_de_aco',
 'Fire Exit Sign': 'placa_saida_emergencia', 'Fire Extinguisher': 'extintor', 'Houseplant': 'planta_de_vaso', 'Keyboard': 'teclado_simples',
 'Lamp': 'luminaria', 'Laptop bag': 'bolsa_notebook', 'Light Cube': 'luz_cubo', 'Light Desk': 'luminaria_de_mesa',
 'Light Floor': 'luminaria_de_chao', 'Light Icosahedron': 'luz_icosaedro', 'Light Switch': 'interruptor', 'Magazine': 'revista',
 'Manhole cover': 'tampa_de_bueiro', 'Medium Book Shelf': 'estante_livros_media', 'Message board': 'quadro_de_avisos',
 'Monitor': 'monitor_simples', 'Mouse': 'mouse_simples', 'Mousepad': 'mousepad', 'Mug With Office Tool': 'caneca_porta_lapis',
 'Mug': 'caneca', 'Night Stand': 'criado_mudo', 'Notebook': 'caderno', 'Office Chair': 'cadeira_de_escritorio',
 'Office Phone': 'telefone_de_mesa', 'Pens': 'canetas', 'Phone': 'telefone', 'Plant - White Pot': 'planta_vaso_branco',
 'Polaroids': 'fotos_polaroid', 'Potted Plant': 'planta_em_vaso', 'Printer': 'impressora', "Rubik's cube": 'cubo_magico',
 'Rug': 'tapete', 'Shelf Small': 'prateleira_pequena', 'Shelf': 'prateleira', 'Skateboard': 'skate',
 'Small Stack of Paper': 'pilha_pequena_de_papel', 'Soda Can': 'lata_de_refrigerante', 'Soda': 'refrigerante',
 'Standing Desk': 'mesa_de_pe', 'Stapler': 'grampeador', 'Sticky Notes': 'blocos_post_it', 'Table Large Circular': 'mesa_redonda_grande',
 'Table Tennis Paddle': 'raquete_pingue_pongue', 'Table tennis table': 'mesa_pingue_pongue', 'Tissue Box': 'caixa_de_lencos',
 'Toilet Paper stack': 'pilha_papel_higienico', 'Toilet': 'vaso_sanitario_simples', 'Towel Rack': 'toalheiro',
 'Trash Bin': 'lixeira', 'Trashcan Small': 'lixeira_pequena', 'Trashcan': 'lixeira_grande', 'Trophy': 'trofeu',
 'Various Stacks of Paper': 'pilhas_de_papel', 'Vending Machine': 'maquina_de_lanches', 'Wall Art 02': 'arte_parede_02',
 'Wall Art 03': 'arte_parede_03', 'Wall Art 05': 'arte_parede_05', 'Wall Art 06': 'arte_parede_06', 'Wall Shelf': 'prateleira_parede',
 'Water Cooler': 'bebedouro_galao', 'Webcam': 'webcam', 'Whiteboard': 'quadro_branco', 'Window Blinds': 'persiana',
 'clipboard': 'prancheta',
 # nomes de peças que David ou versões antigas deram em inglês
 'Book_Pile_1': 'pilha_de_livros_1', 'Book_Pile_1_Alt': 'pilha_de_livros_1_variacao', 'Book_Pile_2': 'pilha_de_livros_2',
 'Book_Pile_2_Alt': 'pilha_de_livros_2_variacao', 'Briefcase': 'maleta', 'Deco_3': 'vaso_decorativo_3',
 'Prop TrashBag 02': 'saco_de_lixo_02', 'Simple_Donut_(alt)': 'rosquinha_mordida', 'book_set': 'conjunto_de_livros',
 'book_single': 'livro_unico', 'plantinha': 'plantinha', 'Objeto': 'objeto', 'Móvel': 'movel',
 'Mac Pro — computador completo': 'mac_pro_computador_completo', 'Vitrine — kombi de 1987': 'vitrine_kombi_1987',
 'Prop Módulo de ventilação 03': 'modulo_de_ventilacao_03', 'Porta FBX 01 fechada — com batente': 'porta_cinza_fechada_com_batente_01',
 'Porta FBX 03 fechada — com batente': 'porta_madeira_fechada_com_batente_03', 'Porta FBX 09 aberta — com batente': 'porta_cinza_aberta_com_batente_09',
 'Porta FBX 09 fechada — com batente': 'porta_cinza_fechada_com_batente_09', 'Porta FBX 01 com batente': 'porta_cinza_com_batente_01',
}

def snake(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s)     # camelCase
    s = re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_').lower()
    return s or 'objeto'

def sem_hash(n):
    """'Desk-7ban171PzCS' -> 'Desk' (códigos aleatórios que vieram dos sites de modelos)"""
    return re.sub(r'-(?=[A-Za-z0-9_-]*[0-9A-Z])[A-Za-z0-9_-]{8,}$', '', n)   # só se tiver número ou maiúscula (não corta "Ar-condicionado")

def traduz(n):
    n = re.sub(r'(\s*\(c[oó]pia\))+$', '', n).strip()
    if n in TRAD: return TRAD[n]
    b = sem_hash(n)
    if b in TRAD: return TRAD[b]
    s = snake(b)
    s = re.sub(r'^porta_psx_', 'porta_retro_', s)     # siglas dos pacotes de modelos não dizem nada
    s = s.replace('_fbx_', '_')
    return s

REGRA_JS = r"""/* [26/11 nomes snake_case] as regras que acham móveis pelo nome aceitam "impressora_xerox" e "galao_de_agua"
   (sem acento e com _) e também olham o nome do item no catálogo */
function hceNomeBate(re,p){const it=(typeof HC_CATALOG_BY_ID!=='undefined')?HC_CATALOG_BY_ID.get(p.catalogId):null;
 const n=s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/_/g,' ');
 const r2=re.__hce||(re.__hce=new RegExp(n(re.source),re.flags));
 for(const t of [p.name||'',it?.name||'']){if(!t)continue;if(re.test(t)||r2.test(n(t)))return true;}return false;}
"""

def patch_regras(h):
    """Aplica as regras de nome novas num HTML do jogo (editor ou build). Serve para o editor e para as próximas builds."""
    def troca(a, b):
        nonlocal h
        assert h.count(a) == 1, (h.count(a), a[:70]); h = h.replace(a, b)
    troca("const VIDA_MOVEIS=[", REGRA_JS + "const VIDA_MOVEIS=[")
    troca("VIDA_MOVEIS.find(([re])=>re.test(p.name||''))", "VIDA_MOVEIS.find(([re])=>hceNomeBate(re,p))")
    troca("AURA_OBJETOS.find(([re])=>re.test(nm))", "AURA_OBJETOS.find(([re])=>hceNomeBate(re,p))")
    troca("Vaso sanit|Sanita|Privada", "Vaso sanit|Sanita(?!ria)|Privada")   # sem acento, "escova_sanitaria" viraria "Banheiro"
    return h

if __name__ == '__main__':
    d = json.load(open(sys.argv[1], encoding='utf-8-sig'))
    apelido, usados = {}, {}
    for cid, nome, cat, pack in d['cat']:
        a = traduz(nome)
        usados.setdefault(a, []).append(cid)
    for a, ids in usados.items():
        if len(ids) == 1: apelido[ids[0]] = a
        else:
            for k, cid in enumerate(ids): apelido[cid] = f'{a}_{chr(97+k) if k < 26 else k}'
    # 03/12/2026: limpeza do catálogo pedida pelo David (nomes vagos ou com número ganharam nome descritivo)
    import os
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'limpeza_catalogo_0312.json')
    if os.path.exists(f): apelido.update(json.load(open(f, encoding='utf-8'))['por_id'])
    # tradução dos nomes de peça (o editor usa isto para renomear o que já está no escritório)
    pecas = {}
    for p in d['pecas']:
        if p[2]: pecas[re.sub(r'(\s*\(c[oó]pia\))+$', '', p[2]).strip()] = traduz(p[2])
    json.dump({'apelido': apelido, 'pecas': pecas}, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(len(apelido), 'apelidos;', len(pecas), 'nomes de peça;', 'sem tradução (inglês?):',
          sorted({traduz(n) for _, n, _, _ in d['cat'] if re.search(r'\b(the|of|with|and|small|large|chair|desk|table|box)\b', traduz(n).replace('_', ' '))}))
