from brownie import accounts, MockV3Aggregator, network, config
from web3 import Web3

DECIMALS = 18
STARTING_PRICE = 2000
LOCAL_DEVELOPMENT_ENVIRONMENTS = ["development", "genache-local"]
FOLKED_LOCAL_ENVIRONMENTS = ["mainnet-fork", "mainnet-fork-dev"]

def get_account():
    if network.show_active() in LOCAL_DEVELOPMENT_ENVIRONMENTS or network.show_active() in FOLKED_LOCAL_ENVIRONMENTS:
        return accounts[0]
    else:
        return accounts.add(config["wallets"]["from_key"])  # Make sure to set up this account in Brownie first
    

def deploy_mocks():
    if len(MockV3Aggregator) <= 0:
        MockV3Aggregator.deploy(DECIMALS, Web3.to_wei(STARTING_PRICE, "ether"), {"from": get_account()}
            )
    print("Mocks Deployed!")