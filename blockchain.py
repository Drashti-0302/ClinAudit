from web3 import Web3

# Ganache RPC
# Sepolia RPC
SEPOLIA_URL = "https://eth-sepolia.g.alchemy.com/v2/gdv16VIzNCUXzVfUscn0C"

w3 = Web3(Web3.HTTPProvider(SEPOLIA_URL))

BLOCKCHAIN_CONNECTED = w3.is_connected()

if BLOCKCHAIN_CONNECTED:
    print("✅ Connected to Sepolia")
else:
    print("⚠️ Sepolia not connected. Blockchain features will be disabled.")

# Contract Address
contract_address = Web3.to_checksum_address(
    "0x936960E1cEDe16DFe5d3374409145C8edFD5582c"
)

# Contract ABI
contract_abi = [
    {
        "anonymous": False,
        "inputs": [
            {"indexed": False, "internalType": "string", "name": "patientId", "type": "string"},
            {"indexed": False, "internalType": "string", "name": "prediction", "type": "string"},
            {"indexed": False, "internalType": "uint256", "name": "confidence", "type": "uint256"},
            {"indexed": False, "internalType": "string", "name": "doctorId", "type": "string"},
            {"indexed": False, "internalType": "uint256", "name": "timestamp", "type": "uint256"}
        ],
        "name": "DiagnosisLogged",
        "type": "event"
    },
    {
        "inputs": [
            {"internalType": "string", "name": "patientId", "type": "string"},
            {"internalType": "string", "name": "prediction", "type": "string"},
            {"internalType": "uint256", "name": "confidence", "type": "uint256"},
            {"internalType": "string", "name": "doctorId", "type": "string"},
            {"internalType": "string", "name": "modelVersion", "type": "string"}
        ],
        "name": "logDiagnosis",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "uint256", "name": "index", "type": "uint256"}
        ],
        "name": "getDiagnosis",
        "outputs": [
            {"internalType": "string", "name": "", "type": "string"},
            {"internalType": "string", "name": "", "type": "string"},
            {"internalType": "uint256", "name": "", "type": "uint256"},
            {"internalType": "string", "name": "", "type": "string"},
            {"internalType": "string", "name": "", "type": "string"},
            {"internalType": "uint256", "name": "", "type": "uint256"}
        ],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "getRecordCount",
        "outputs": [
            {"internalType": "uint256", "name": "", "type": "uint256"}
        ],
        "stateMutability": "view",
        "type": "function"
    }
]

contract = w3.eth.contract(
    address=contract_address,
    abi=contract_abi
)


if __name__ == "__main__":

    import time

    account = w3.eth.accounts[0]

    start = time.perf_counter()

    
    
    
    tx_hash = contract.functions.logDiagnosis(
        "P001",
        "Pneumonia",
        92,
        "DOC001",
        "ResNet50-v1"
    ).transact({
        "from": account
    })

    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

    end = time.perf_counter()

    total_latency = (end - start) * 1000

    print("Gas Used :", receipt.gasUsed)
    print("End-to-End Logging Latency :", round(total_latency, 2), "ms")