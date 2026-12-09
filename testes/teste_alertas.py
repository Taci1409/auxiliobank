from seguranca.alerta import registrar_alerta, exibir_alertas

# Maria possui ID 2
registrar_alerta(2, "Aviso: atividade incomum identificada na conta.")

exibir_alertas(2)