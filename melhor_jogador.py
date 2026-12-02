highest_score = None
best_player = ""

# 1. Abre o arquivo usando o bloco 'with' (fecha automaticamente após o uso)
with open("jogadores.txt", "r", encoding="utf-8") as file:
    # 2. Itera linha por linha diretamente, economizando memória
    for line in file:
        clean_line = line.strip()
        
        # Ignora linhas em branco ou sem vírgula
        if not clean_line or "," not in clean_line:
            continue

        # 3. Separa o nome da pontuação dividindo apenas na última vírgula
        name, pts_str = clean_line.rsplit(",", 1)
        name = name.strip()
        pts_str = pts_str.strip()

        # 4. Trata possíveis erros de conversão de texto para número
        try:
            pts = int(pts_str)
            if highest_score is None or pts > highest_score:
                highest_score = pts
                best_player = name
        except ValueError:
            continue

# 5. Exibe o resultado final com validação
if highest_score is not None:
    print(f"Melhor jogador: {best_player} com {highest_score} pontos")
else:
    print("Nenhum registro válido foi encontrado no arquivo.")