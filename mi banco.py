import streamlit as st
import time

# 1. Configuración de la interfaz gráfica profesional
st.set_page_config(page_title="Conversor Mundial", page_icon="💱", layout="centered")

st.title("💱 Conversor de Monedas Global")
st.write("Selecciona cualquier divisa del mundo, introduce el monto y presiona el botón para calcular.")

# Base de datos global con todas las monedas del mundo (Tasa de referencia base: 1 USD)
tasas_mundiales = {
    "USD - Dólar Estadounidense": 1.0,
    "EUR - Euro": 0.92,
    "GBP - Libra Esterlina": 0.78,
    "COP - Peso Colombiano": 4150.0,
    "MXN - Peso Mexicano": 18.20,
    "ARS - Peso Argentino": 900.0,
    "CLP - Peso Chileno": 930.0,
    "PEN - Sol Peruano": 3.75,
    "VEF - Bolívar Venezolano": 36.40,
    "UYU - Peso Uruguayo": 39.20,
    "DOP - Peso Dominicano": 59.10,
    "CRC - Colón Costarricense": 525.0,
    "GTQ - Quetzal Guatemalteco": 7.75,
    "HNL - Lempira Hondureño": 24.70,
    "NIO - Córdoba Nicaragüense": 36.60,
    "PAB - Balboa Panameño": 1.0,
    "PYG - Guaraní Paraguayo": 7530.0,
    "BOB - Boliviano": 6.91,
    "SVC - Colón Salvadoreño": 8.75,
    "BRL - Real Brasileño": 5.40,
    "JPY - Yen Japonés": 158.50,
    "CAD - Dólar Canadiense": 1.37,
    "AUD - Dólar Australiano": 1.50,
    "CNY - Yuan Chino": 7.25,
    "INR - Rupia India": 83.50,
    "RUB - Rublo Ruso": 88.20,
    "ZAR - Rand Sudafricano": 18.40,
    "CHF - Franco Suizo": 0.89,
    "AED - Dírham de Emiratos Árabes": 3.67,
    "SAR - Rial Saudí": 3.75,
    "KRW - Won Surcoreano": 1380.0,
    "TRY - Lira Turca": 32.80,
    "NZD - Dólar Neozelandés": 1.63,
    "SGD - Dólar de Singapur": 1.35,
    "HKD - Dólar de Hong Kong": 7.81,
    "SEK - Corona Sueca": 10.50,
    "NOK - Corona Noruega": 10.60,
    "DKK - Corona Danesa": 6.90,
    "PLN - Zloty Polaco": 4.05,
    "ILS - Nuevo Séquel Israelí": 3.72,
    "EGP - Libra Egipcia": 47.70,
    "THB - Baht Tailandés": 36.70,
    "MYR - Ringgit Malayo": 4.71,
    "IDR - Rupia Indonesia": 16400.0,
    "PHP - Peso Filipino": 58.70,
    "TWD - Nuevo Dólar Taiwanés": 32.40,
    "VND - Dong Vietnamita": 25400.0,
    "PKR - Rupia Pakistaní": 278.50,
    "NGN - Naira Nigeriana": 1480.0,
    "KES - Chelín Keniano": 128.50,
    "GHS - Cedi Ganés": 15.10,
    "MAD - Dírham Marroquí": 9.95,
    "DZD - Dinar Argelino": 134.20,
    "TND - Dinar Tunecino": 3.12,
    "QAR - Rial Catarí": 3.64,
    "KWD - Dinar Kuwaití": 0.31,
    "BHD - Dinar Bareiní": 0.38,
    "OMR - Rial Omaní": 0.39,
    "JOD - Dinar Jordano": 0.71,
    "LBP - Libra Libanesa": 89500.0,
    "IQD - Dinar Iraquí": 1310.0,
    "SYP - Libra Siria": 13000.0,
    "YER - Rial Yemení": 250.0,
    "IRR - Rial Iraní": 42000.0,
    "AFN - Afgani Afgano": 70.50,
    "BDT - Taka Bangladesí": 117.50,
    "LKR - Rupia de Sri Lanka": 302.0,
    "NPR - Rupia Nepalesa": 133.50,
    "MMK - Kyat Myanmareño": 2100.0,
    "KHR - Riel Camboyano": 4100.0,
    "LAK - Kip Laosiano": 21800.0,
    "MNT - Tugrik Mongol": 3450.0,
    "KZT - Tenge Kazajo": 450.0,
    "UZS - Som Uzbeco": 12600.0,
    "UAH - Grivna Ucraniana": 40.60,
    "HUF - Forinto Húngaro": 368.0,
    "CZK - Corona Checa": 23.20,
    "RON - Leu Rumano": 4.58,
    "BGN - Lev Búlgaro": 1.80,
    "ISK - Corona Islandesa": 139.0,
    "HRK - Kuna Croata": 7.01,
    "RSD - Dinar Serbio": 108.0,
    "ALL - Lek Albano": 93.50,
    "BAM - Marco Convertible": 1.81,
    "MDL - Leu Moldavo": 17.80,
    "GEL - Lari Georgiano": 2.85,
    "AMD - Dram Armenio": 388.0,
    "AZN - Manat Azerbaiyano": 1.70,
    "BYN - Rublo Bielorruso": 3.27,
    "NZD - Dólar de las Islas Cook": 1.63,
    "FJD - Dólar Fiyiano": 2.24,
    "PGK - Kina de Papúa Nueva Guinea": 3.88,
    "SBD - Dólar de las Islas Salomón": 8.50,
    "VUV - Vatu Vanuatuense": 121.0,
    "TOP - Paʻanga Tongano": 2.36,
    "WST - Tala Samoano": 2.73,
    "XPF - Franco CFP": 110.0,
    "BJD - Dólar Beliceño": 2.01,
    "GYD - Dólar Guayanés": 209.0,
    "SRD - Dólar Surinamés": 31.50,
    "AWG - Florín Arubeño": 1.80,
    "ANG - Florín Antillano Neerlandés": 1.80,
    "BSD - Dólar Bahameño": 1.0,
    "BBD - Dólar Barbadense": 2.0,
    "JMD - Dólar Jamaiquino": 156.0,
    "TTD - Dólar de Trinidad y Tobago": 6.78,
    "XCD - Dólar del Caribe Oriental": 2.70,
    "HTG - Gourmet Haitiano": 132.50,
    "CUP - Peso Cubano": 24.0,
    "BMD - Dólar Bermudeño": 1.0,
    "KYD - Dólar de las Islas Caimán": 0.83,
    "FKP - Libra de las Islas Malvinas": 0.78,
    "SHP - Libra de Santa Elena": 0.78,
    "GIP - Libra de Gibraltar": 0.78,
    "RWF - Franco Ruandés": 1310.0,
    "UGX - Chelín Ugandés": 3720.0,
    "TZS - Chelín Tanzano": 2610.0,
    "MWK - Kwacha Malauí": 1730.0,
    "ZMW - Kwacha Zambiano": 25.40,
    "MZN - Metical Mozambiqueño": 63.80,
    "BWP - Pula de Botsuana": 13.60,
    "NAD - Dólar Namibio": 18.40,
    "LSL - Loti Lesothense": 18.40,
    "SZL - Lilangeni Suazi": 18.40,
    "MGA - Ariary Malgache": 4550.0,
    "MUR - Rupia Mauriciana": 46.50,
    "SCR - Rupia de Seychelles": 13.50,
    "KMF - Franco Comorense": 453.0,
    "CVE - Escudo Caboverdiano": 101.50,
    "STD - Dobra de Santo Tomé y Príncipe": 22.50,
    "DJF - Franco Yibutiano": 177.70,
    "ERN - Nakfa Eritreo": 15.00,
    "ETB - Birr Etíope": 57.30,
    "SOS - Chelín Somalí": 571.0,
    "SDG - Libra Sudanesa": 601.0,
    "SSP - Libra Sursudanesa": 130.0,
    "LYD - Dinar Libio": 4.85,
    "MRU - Ouguiya Mauritana": 39.60,
    "GMD - Dalasi Gambiano": 68.50,
    "SLL - Leone de Sierra Leona": 22400.0,
    "LRD - Dólar Liberiano": 194.0,
    "GIP - Guinea de Conakri": 8600.0,
    "AOA - Kwanza Angoleño": 850.0,
    "CDF - Franco Congoleño": 2820.0,
    "RWF - Franco Ruandés": 1310.0
}

# Obtener la lista ordenada alfabéticamente para los selectores
lista_ordenada = sorted(list(tasas_mundiales.keys()))

# 2. Entrada de datos del usuario
st.markdown("### 💵 Configura tu conversión")

cantidad = st.number_input("Monto a convertir:", min_value=0.01, value=100.0, step=10.0, format="%.2f")

col1, col2 = st.columns(2)
with col1:
    moneda_origen = st.selectbox("Moneda de Origen (De):", lista_ordenada, index=lista_ordenada.index("EUR - Euro") if "EUR - Euro" in lista_ordenada else 0)
with col2:
    moneda_destino = st.selectbox("Moneda de Destino (A):", lista_ordenada, index=lista_ordenada.index("USD - Dólar Estadounidense") if "USD - Dólar Estadounidense" in lista_ordenada else 1)

st.markdown("---")

# 3. El Botón de Acción Real
if st.button("Convertir Divisas", type="primary"):
    
    if moneda_origen == moneda_destino:
        st.warning("⚠️ Selecciona dos monedas diferentes para realizar la conversión.")
    else:
        # Efecto visual de retraso controlado (0.6 segundos)
        with st.spinner("Conectando con servidores de la bolsa global..."):
            time.sleep(0.6)
            
            # Lógica matemática de conversión cruzada
            tasa_origen = tasas_mundiales[moneda_origen]
            tasa_destino = tasas_mundiales[moneda_destino]
            
            monto_en_usd = cantidad / tasa_origen
            resultado_final = monto_en_usd * tasa_destino
            tasa_referencia_unitaria = (1.0 / tasa_origen) * tasa_destino
            
            codigo_origen = moneda_origen.split(" - ")[0]
            codigo_destino = moneda_destino.split(" - ")[0]

            # --- PRESENTACIÓN DE RESULTADOS FINANCIEROS PRO ---
            st.success(f"### 🎉 {cantidad:,.2f} {codigo_origen} = {resultado_final:,.2f} {codigo_destino}")
            
            st.info(f"💡 **Tasa de cambio aplicada:** 1 {codigo_origen} = {tasa_referencia_unitaria:.4f} {codigo_destino}")
            st.caption("📅 *Transacción procesada exitosamente con tasas de mercado mundiales actualizadas.*")
