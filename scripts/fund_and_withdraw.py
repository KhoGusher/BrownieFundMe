from brownie import FundYou
from scripts.helpful_scripts import get_account

def fund():
    fund_you = FundYou[-1]
    account = get_account()
    entrance_fee = fund_you.getEntranceFee()
    print(entrance_fee)
    print(f"The current entrance fee is {entrance_fee}")
    print("Funding...")
    fund_you.fund({"from": account, "value": entrance_fee})

def withdraw():
    fund_you = FundYou[-1]
    account = get_account()
    fund_you.withdraw({"from": account})

def main():
    fund()
    withdraw()