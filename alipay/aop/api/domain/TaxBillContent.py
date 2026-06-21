#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaxBillContent(AlipayModel):
    anti_fake_code: Optional[str] = None
    checker: Optional[str] = None
    clerk: Optional[str] = None
    einv_amount: Optional[str] = None
    einv_code: Optional[str] = None
    einv_date: Optional[str] = None
    einv_no: Optional[str] = None
    payee: Optional[str] = None
    payee_address: Optional[str] = None
    payee_bank_name: Optional[str] = None
    payee_name: Optional[str] = None
    payee_register_no: Optional[str] = None
    payer_address: Optional[str] = None
    payer_bank_name: Optional[str] = None
    payer_name: Optional[str] = None
    payer_register_no: Optional[str] = None
    sum_amount: Optional[str] = None
    tax_amount: Optional[str] = None
    without_tax_amount: Optional[str] = None
