def agendar_corte(horarios_marcados, horario_solicitado):
    if horario_solicitado in horarios_marcados:
        return "Horario ocupado"
    else:
        horarios_marcados.append(horario_solicitado)
        return "Horario agendado"

horarios = ["09:00", "10:00", "11:00"]

novo_horario = "10:00"
resultado = agendar_corte(horarios, novo_horario)
print(resultado)

novo_horario = "12:00"
resultado = agendar_corte(horarios, novo_horario)
print(resultado)