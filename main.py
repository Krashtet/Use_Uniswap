import os
from uniswap import Uniswap
from dotenv import load_dotenv
from decimal import Decimal
from web3 import Web3

load_dotenv()

PROVIDER = os.getenv("PROVIDER")
assert PROVIDER, "Добавь RPC URL в .env как PROVIDER"

w3 = Web3(Web3.HTTPProvider(PROVIDER))

ERC20_DECIMALS_ABI = [
	{"name":"decimals","outputs":[{"type":"uint8","name":""}],"inputs":[],"stateMutability":"view","type":"function"}
]

def read_decimals(token_address: str) -> int:
	return w3.eth.contract(Web3.to_checksum_address(token_address), abi=ERC20_DECIMALS_ABI).functions.decimals().call()

uniswap = Uniswap(address=None, private_key=None, provider=PROVIDER, version=2)

# Some token addresses we'll be using later in this guide
eth = "0x0000000000000000000000000000000000000000"
bat = "0x0D8775F648430679A709E98d2b0Cb6250d2887EF"
dai = "0x6B175474E89094C44Da98b954EedeAC495271d0F"
usdc = "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"
usdt = "0xdAC17F958D2ee523a2206206994597C13D831ec7"


# Returns the amount you get for 1 ETH (10^18 wei)
amount_out_raw = uniswap.get_price_input(eth, dai, 10**6)
_dai_decimals = read_decimals(usdc)
amount_out = Decimal(amount_out_raw) / (Decimal(10) ** _dai_decimals)
print(amount_out)  # за 1 ETH
