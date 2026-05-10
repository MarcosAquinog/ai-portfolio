from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_font("Helvetica", size=12)

contenido = """
MANUAL DE PRODUCTOS FINANCIEROS - BANREGIO

TARJETAS DE CREDITO

Banregio ofrece tres tipos de tarjetas de credito:

1. Tarjeta Clasica
- Limite de credito: hasta 15,000 pesos
- Tasa de interes anual: 36%
- Sin anualidad el primer año
- Beneficios: descuentos en gasolineras y supermercados

2. Tarjeta Gold
- Limite de credito: hasta 50,000 pesos
- Tasa de interes anual: 28%
- Anualidad: 1,200 pesos anuales
- Beneficios: seguro de viaje, acceso a salas VIP en aeropuertos

3. Tarjeta Platinum
- Limite de credito: hasta 150,000 pesos
- Tasa de interes anual: 22%
- Anualidad: 3,500 pesos anuales
- Beneficios: concierge 24/7, seguro de vida, cashback 2%

CREDITOS EMPRESARIALES

Banregio se especializa en creditos para PyMEs con las siguientes opciones:

1. Credito Capital de Trabajo
- Monto: desde 100,000 hasta 5,000,000 pesos
- Plazo: 12 a 36 meses
- Tasa: desde 14% anual
- Requisitos: 2 años de operacion, estados financieros

2. Credito de Expansion
- Monto: desde 500,000 hasta 20,000,000 pesos
- Plazo: hasta 60 meses
- Tasa: desde 12% anual
- Requisitos: 3 años de operacion, garantia hipotecaria

CUENTAS DE AHORRO

1. Cuenta Basica
- Sin saldo minimo
- Tarjeta de debito incluida
- Sin comisiones por mantenimiento

2. Cuenta Premium
- Saldo minimo: 10,000 pesos
- Rendimiento: 7% anual
- Transferencias ilimitadas gratuitas
- Atencion personalizada

HORARIOS Y SUCURSALES

Banregio cuenta con 209 sucursales en 22 estados de Mexico.
Horario de atencion: Lunes a Viernes de 9:00 a 16:00 horas.
Banca en linea disponible las 24 horas.
Centro de atencion telefonica: 800-BANREGIO
"""

for linea in contenido.split('\n'):
    pdf.cell(0, 8, linea, ln=True)

pdf.output("banregio_manual.pdf")
print("PDF creado exitosamente!")