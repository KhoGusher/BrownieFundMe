from brownie import FundYou, exceptions, accounts, network
from scripts.helpful_scripts import get_account, LOCAL_DEVELOPMENT_ENVIRONMENTS
from scripts.deploy import deploy_fund_you
import pytest

def test_can_fund_and_withdraw():
    account = get_account()
    fund_you = deploy_fund_you()
    entrance_fee = fund_you.getEntranceFee()
    tx = fund_you.fund({"from": account, "value": entrance_fee})
    tx.wait(1)
    assert fund_you.addressToAmountFunded(account.address) == entrance_fee
    tx2 = fund_you.withdraw({"from": account})
    tx2.wait(1)
    assert fund_you.addressToAmountFunded(account.address) == 0


def test_only_owner_can_withdraw():
    if network.show_active not in LOCAL_DEVELOPMENT_ENVIRONMENTS:
        pytest.skip("Only for local testing")
    fund_you = deploy_fund_you()
    account = get_account()
    fund_you.fund({"from": account, "value": fund_you.getEntranceFee()})
    bad_actor = accounts.add()
    with pytest.raises(exceptions.VirtualMachineError):
        fund_you.withdraw({"from": bad_actor})