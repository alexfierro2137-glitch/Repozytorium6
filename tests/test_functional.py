import pytest

from src.manager import Manager
from src.models import Parameters, ApartmentSettlement, TenantSettlement
from src.models import Bill

def test_due_pln():
    parameters = Parameters()
    manager = Manager(parameters)
    assert manager.create_tenants_settlements()==manager.get_apartment_costs()
    rozliczenie_apt=manager.get_settlement("apart-polanka", 2024, 31)
    rozliczenia_tennants=manager.create_tenants_settlements(rozliczenie_apt)
    licznik=0
    for tenant_settlement in rozliczenia_tennants:
        licznik += tenant_settlement.total_due_pln
    assert licznik== rozliczenie_apt.total_due_pln

def test_debtors():
    parameters = Parameters()
    manager = Manager(parameters)
    assert manager.get_debtorts()



def test_annual_report():
    parameters = Parameters()
    manager = Manager(parameters)
    assert manager.get_annual_report()