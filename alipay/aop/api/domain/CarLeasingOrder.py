#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarLeasingOrder(AlipayModel):
    cert_no: Optional[str] = None
    coc_file: Optional[str] = None
    company_name: Optional[str] = None
    dealer_company_name: Optional[str] = None
    down_payment_percent: Optional[str] = None
    installment_periods: Optional[str] = None
    insurance_policy_file: Optional[str] = None
    invoice_file: Optional[str] = None
    legal_representative_cert_no: Optional[str] = None
    legal_representative_name: Optional[str] = None
    loan_amount: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    remark: Optional[str] = None
    sales_contract_file: Optional[str] = None
    sales_contract_id: Optional[str] = None
    uscc: Optional[str] = None
    veh_model: Optional[str] = None
    veh_price: Optional[str] = None
    vin: Optional[str] = None
