from brownie import FundYou, network, config, MockV3Aggregator
from scripts.helpful_scripts import deploy_mocks, get_account, LOCAL_DEVELOPMENT_ENVIRONMENTS
from web3 import Web3


def deploy_fund_you():
    account = get_account()

    if network.show_active() not in LOCAL_DEVELOPMENT_ENVIRONMENTS:
        price_feed_address = config["networks"][network.show_active()]["eth_usd_price_feed"]    
    else:
        deploy_mocks()
    
        price_feed_address = MockV3Aggregator[-1].address
    
    fund_you = FundYou.deploy(price_feed_address, {"from": account}, publish_source=config["networks"][network.show_active()].get("verify"))
    print(f"Contract deployed to {fund_you.address}")


def main():
    deploy_fund_you()