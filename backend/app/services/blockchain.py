from web3 import Web3
import os, json

w3 = Web3(Web3.HTTPProvider(os.getenv("CHAIN_RPC_URL")))

with open("contract_abi.json") as f:
    contract_abi = json.load(f)

contract = w3.eth.contract(address=os.getenv("CONTRACT_ADDRESS"), abi=contract_abi)

def purchase_content(buyer_address: str, private_key: str, content_id: int):
    txn = contract.functions.purchase(content_id).build_transaction({
        'from': buyer_address,
        'nonce': w3.eth.get_transaction_count(buyer_address),
        'gas': 2000000,
        'gasPrice': w3.to_wei('5', 'gwei')
    })
    signed = w3.eth.account.sign_transaction(txn, private_key)
    tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
    return w3.to_hex(tx_hash)
