import ipfshttpclient

client = ipfshttpclient.connect("/ip4/127.0.0.1/tcp/5001")

def upload_to_ipfs(file_path: str):
    res = client.add(file_path)
    return res['Hash']
