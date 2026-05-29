def gerar_apuracao(candidatos, votos_validos):
    print("\n=== RESULTADO DA APURAÇÃO ===")
    
    candidatos_ordenados = sorted(
        candidatos.values(),
        key=lambda c: c.votos,
        reverse=True
    )
    
    for c in candidatos_ordenados:
        perc = (c.votos / votos_validos * 100) if votos_validos > 0 else 0
        print(f"{c.nome} ({c.partido}): {c.votos} votos ({perc:.1f}%)")
        
    if candidatos_ordenados:
        print(f"\nVENCEDOR: {candidatos_ordenados[0].nome}")