from flask import Flask, request, jsonify
import nmap
import json

# Initialize Flask app
app = Flask(__name__)

# Initialize python-nmap
try:
    nm = nmap.PortScanner()
except nmap.PortScannerError:
    print("Nmap not found. Please install it on your system.")
    exit()

@app.route('/scan', methods=['POST'])
def scan_host():
    """
    Receives a host IP in a POST request, scans it with Nmap,
    and returns the results as JSON.
    """
    data = request.get_json()
    if not data or 'host' not in data:
        return jsonify({'error': 'Invalid request. "host" not provided.'}), 400

    target_host = data['host']

    try:
        # Example scan arguments: -sV for version detection, -O for OS detection.
        # Scans the top 20 most common ports for speed.
        # You can customize these arguments for more thorough scans.
        scan_args = '-sV -O --top-ports 20'
        nm.scan(hosts=target_host, arguments=scan_args)

        # nmap.PortScanner().analyse_nmap_xml_scan() returns a dict
        # with a 'scan' object that contains all the information.
        # We return the first (and only) host's scan result.
        if target_host not in nm.all_hosts():
            return jsonify({'error': f'Host {target_host} appears to be down or unreachable.'})

        # Return the results for the scanned host
        result = nm[target_host]
        return jsonify(result)

    except nmap.PortScannerError as e:
        return jsonify({'error': f'Nmap error: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'An unexpected error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    # Runs the server on 0.0.0.0 to be accessible from other machines.
    app.run(host='0.0.0.0', port=5000)