import streamlit as st

st.set_page_config(
    page_title="Jokes on You",
    page_icon="👅",
    layout="wide"
)

PASSWORD = "01101000010111100001"

st.title("HAHAHAHA 🤡👅 JOKES ON YOU")
st.subheader("Not Everyone Can Come In")

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.write(
        "Sistem mengunci petunjuk terakhir. "
        "Masukkan jawaban Anda."
    )

    entered = st.text_input(
        "Masukkan Password",
        type="password",
        placeholder="Masukkan Password dari Clue Sebelumnya..."
    )

    if st.button("BUKA AKSES"):
        if entered.strip().upper() == PASSWORD:
            st.session_state.authenticated = True
            st.success("SELAMAT ANDA BERHASIL MASUK HAHAHAHA")
            st.rerun()
        else:
            st.error("ACCESS DENIED.")
            st.error("Lihat File Pass dan Word di Clue Sebelumnya.")

else:
    st.success("ACCESS GRANTED")
    st.markdown("### 🗂️ FINAL ROUND")
    st.info(
        "Selamat, Detektif. Kau berhasil bertahan hingga babak final. Sangat sedikit orang di kota ini yang memiliki ketajaman akal untuk melangkah sejauh ini, melampaui kepanikan masal dan analisis dangkal para aparat Gotham."
        "Di hadapanmu sekarang tergelar teka-teki terakhir—sebuah mahakarya simetri yang kurancang khusus untuk menguji batas kecerdasanmu. Setiap baris puisi yang kau baca bukanlah sekadar ratapan atau ancaman kosong, melainkan deretan petunjuk transparan yang sengaja kutelanjangi di hadapan matamu. Rahasia terbesar tidak pernah tersembunyi di kedalaman malam, melainkan terpampang jelas di garis paling awal."
        "Sekarang, tunjukkan padaku... siapa aku sebenarnya?"
    )
    st.info("Truth is not always hidden inside the words.")

    st.image("puisi.png", caption="Look First", use_container_width=True)

    st.divider()

    
    st.subheader("Siapa Pelakunya??")
    answer = st.text_input(
        "Siapa Pelakunya?",
        placeholder="Masukkan nama tersangka..."
    )

    if st.button("SUBMIT FINAL ANSWER"):
        normalized = "".join(answer.lower().split())

        if normalized == "jamesnygma":
            st.balloons()
            st.success("CASE SOLVED — James Nygma adalah pelakunya.")
        else:
            st.warning("Jawaban belum tepat. Periksa kembali pola pada Puisi tersebut.")
