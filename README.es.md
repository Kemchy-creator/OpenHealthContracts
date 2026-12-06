# OpenHealthContracts

Prototipo independiente de código abierto para control financiero de convenios de salud pública. No representa una implementación institucional ni cuenta con adopción pública acreditada.

Calcula saldo, porcentaje comprometido, alertas de vencimiento y meses estimados hasta agotamiento. No almacena datos ni incluye autenticación. Las proyecciones suponen gasto mensual constante.

Instalar: `python -m pip install -r requirements.txt`.
Ejecutar: `python -m uvicorn app.main:app --reload`.
Abrir http://127.0.0.1:8000/docs. Pruebas: `python -m pytest`.
