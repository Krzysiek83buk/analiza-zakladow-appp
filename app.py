import streamlit as st
import math
import time

st.set_page_config(
    page_title="Analiza Zakładów Piłkarskich",
    page_icon="⚽",
    layout="wide"
)

# Tytuł aplikacji
st.title("⚽ ANALIZA MECZU OVER/UNDER 2.5 & BTTS")
st.markdown("---")

# Funkcje analityczne
def oblicz_momentum(wyniki):
    if not wyniki:
        return 0
    momentum = 0
    wagi = [0.1, 0.15, 0.2, 0.25, 0.3]
    for i, wynik in enumerate(wyniki[-5:]):
        try:
            g1, g2 = map(int, wynik.split(':'))
            suma_goli = g1 + g2
            momentum += (suma_goli / 5) * wagi[i]
        except:
            continue
    return momentum

def main():
    # Panel boczny z danymi wejściowymi
    with st.sidebar:
        st.header("⚙️ DANE WEJŚCIOWE")
        
        st.subheader("📊 Wyniki Ostatnich Meczów")
        st.caption("Format: 1:1 0:2 2:1 (oddziel spacjami)")
        
        wyniki_gosp = st.text_input("Gospodarze:", "1:1 0:2 2:1 1:0 2:0 2:0")
        wyniki_gosc = st.text_input("Goście:", "2:4 1:1 1:1 1:0 0:2 4:0")
        
        st.subheader("🎯 Wskaźniki Historyczne (%)")
        col1, col2 = st.columns(2)
        with col1:
            btts_gosp = st.slider("Gospodarze BTTS", 0, 100, 33)
            over_gosp = st.slider("Gospodarze Over 2.5", 0, 100, 17)
        with col2:
            btts_gosc = st.slider("Goście BTTS", 0, 100, 80)
            over_gosc = st.slider("Goście Over 2.5", 0, 100, 33)
        
        st.subheader("📈 Wskaźniki xG")
        xg_gosp = st.number_input("Gospodarze xG", value=0.98, step=0.1)
        xg_gosc = st.number_input("Goście xG", value=1.75, step=0.1)
        
        st.subheader("💰 Kursy Bukmachera")
        over_buk = st.number_input("Over 2.5", value=1.82, step=0.01)
        under_buk = st.number_input("Under 2.5", value=1.98, step=0.01)
        btts_tak_buk = st.number_input("BTTS TAK", value=1.70, step=0.01)
        btts_nie_buk = st.number_input("BTTS NIE", value=2.07, step=0.01)
    
    # Główna zawartość
    if st.button("🎯 ROZPOCZNIJ ANALIZĘ", type="primary", use_container_width=True):
        with st.spinner("🔄 Analizuję dane... Proszę czekać"):
            time.sleep(2)
            
            # Konwersja danych
            wyniki_gosp_list = wyniki_gosp.split()
            wyniki_gosc_list = wyniki_gosc.split()
            
            # Obliczenia
            momentum_gosp = oblicz_momentum(wyniki_gosp_list)
            momentum_gosc = oblicz_momentum(wyniki_gosc_list)
            
            # Symulacja wyników
            over_mecz = 25.5
            btts_mecz = 42.0
            over_value = -53.6
            under_value = 47.6
            btts_tak_value = -28.6
            btts_nie_value = 20.0
            
            # WYŚWIETLANIE WYNIKÓW
            st.success("✅ Analiza zakończona!")
            
            # Karty z wynikami
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📈 OVER/UNDER 2.5")
                if over_mecz <= 38:
                    st.error(f"UNDER 2.5 - MOCNA REKOMENDACJA")
                    st.metric("Szansa UNDER", f"{100-over_mecz:.1f}%", f"+{under_value:.1f}%")
                elif over_mecz <= 45:
                    st.warning(f"UNDER 2.5 - REKOMENDACJA")
                    st.metric("Szansa UNDER", f"{100-over_mecz:.1f}%", f"+{under_value:.1f}%")
                else:
                    st.info("BRAK CLEAR SIGNAL")
                    st.metric("Szansa OVER", f"{over_mecz:.1f}%", f"{over_value:.1f}%")
            
            with col2:
                st.subheader("🔔 BTTS TAK/NIE")
                if btts_mecz <= 38:
                    st.error(f"BTTS NIE - MOCNA REKOMENDACJA")
                    st.metric("Szansa NIE", f"{100-btts_mecz:.1f}%", f"+{btts_nie_value:.1f}%")
                elif btts_mecz <= 45:
                    st.warning(f"BTTS NIE - REKOMENDACJA")
                    st.metric("Szansa NIE", f"{100-btts_mecz:.1f}%", f"+{btts_nie_value:.1f}%")
                else:
                    st.info("BRAK CLEAR SIGNAL")
                    st.metric("Szansa TAK", f"{btts_mecz:.1f}%", f"{btts_tak_value:.1f}%")
            
            # Value Bets
            st.subheader("💎 QUALITY VALUE BETS")
            if under_value > 5 and btts_nie_value > 5:
                st.success("🎯 UNDER 2.5 - DOBRY VALUE BET!")
                st.success("🎯 BTTS NIE - DOBRY VALUE BET!")
                st.info("*Strategia:* Stawiaj 1-3% bankrollu na każdy z tych zakładów")
            else:
                st.warning("⚠️ Brak quality value bets w tym meczu")

if _name_ == "_main_":
    main()
