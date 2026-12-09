import os
import requests
import streamlit as st

OLLAMA = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL = os.getenv("MODEL", "llama3.2:1b")
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "")

st.title("Mon assistant IA")

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Posez votre question"):
    st.session_state.msgs.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ] + st.session_state.msgs

    with st.spinner("Réflexion..."):
        try:
            r = requests.post(
                f"{OLLAMA}/api/chat",
                json={
                    "model": MODEL,
                    "messages": messages,
                    "stream": False
                },
                timeout=300,
            )

            r.raise_for_status()
            answer = r.json()["message"]["content"]

        except requests.exceptions.ConnectionError:
            st.error(
                "Le serveur Ollama est inaccessible. "
                "Redémarrez-le avec docker compose start ollama."
            )
            st.stop()

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                st.error(
                    f"Le modèle {MODEL} est introuvable. "
                    f"Exécutez docker compose exec ollama ollama pull {MODEL}."
                )
            else:
                st.error("Le serveur Ollama a retourné une erreur.")

            st.stop()

        except requests.exceptions.Timeout:
            st.error("Le délai de réponse est dépassé. Réessayez.")
            st.stop()

        except (KeyError, ValueError):
            st.error("La réponse reçue d'Ollama est invalide.")
            st.stop()

    st.session_state.msgs.append({"role": "assistant", "content": answer})
    st.chat_message("assistant").write(answer)