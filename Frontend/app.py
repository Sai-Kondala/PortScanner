import streamlit as st
import requests
import pandas as pd
import json

# --- Configuration ---
# IMPORTANT: When deploying, change this URL to your backend's public IP address or domain.
# For local testing, "http://127.0.0.1:5000/scan" is correct if the backend runs on the same machine.
BACKEND_URL = "http://127.0.0.1:5000/scan"

# --- Page Setup ---
st.set_page_config(
    page_title="Cyberscan UI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Cyberscan: Network Security Scanner")
st.markdown("A simple UI to interact with an Nmap scanning backend. Enter an IP address or hostname to begin.")

# --- Main Application ---
target_ip = st.text_input("Enter Target IP Address or Hostname", "scanme.nmap.org")

if st.button("🚀 Launch Scan"):
    if not target_ip:
        st.warning("Please enter a target to scan.")
    else:
        with st.spinner(f"Scanning {target_ip}... This might take a moment."):
            try:
                # --- API Call ---
                response = requests.post(BACKEND_URL, json={'host': target_ip}, timeout=300)
                response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
                scan_results = response.json()

                # --- Display Results ---
                if "error" in scan_results:
                    st.error(f"Scanner Error: {scan_results['error']}")
                else:
                    st.success(f"Scan completed successfully for **{target_ip}**!")

                    # --- Host Information ---
                    st.subheader("Host Information")
                    host_info = {
                        "Hostname": scan_results.get('hostnames', [{}])[0].get('name', 'N/A'),
                        "IP Address": target_ip,
                        "Status": scan_results.get('status', {}).get('state', 'N/A')
                    }
                    st.json(host_info)

                    # --- OS Detection ---
                    if scan_results.get('osmatch'):
                        st.subheader("Operating System Guess")
                        os_data = scan_results['osmatch'][0]
                        st.write(f"**Best Guess:** {os_data.get('name')} (Accuracy: {os_data.get('accuracy')}%)")

                    # --- Open Ports Table ---
                    st.subheader("Open Ports and Services")
                    port_info = []
                    protocols = ['tcp', 'udp'] # Check for both protocols
                    for proto in protocols:
                        if proto in scan_results:
                            for port, details in scan_results[proto].items():
                                port_info.append({
                                    "Port": f"{port}/{proto}",
                                    "State": details.get('state'),
                                    "Service": details.get('name'),
                                    "Product": details.get('product'),
                                    "Version": details.get('version'),
                                })

                    if port_info:
                        df = pd.DataFrame(port_info)
                        st.dataframe(df, use_container_width=True)
                    else:
                        st.info("No open ports were found according to the scan policy.")

            except requests.exceptions.RequestException as e:
                st.error(f"Connection Error: Failed to connect to the backend at {BACKEND_URL}. Is it running?")
                st.error(f"Details: {e}")
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")