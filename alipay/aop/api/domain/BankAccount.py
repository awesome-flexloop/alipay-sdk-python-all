#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BankAccount(AlipayModel):
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    bank_branch_code: Optional[str] = None
    bank_branch_name: Optional[str] = None
    bank_city_name: Optional[str] = None
    bank_code: Optional[str] = None
    bank_name: Optional[str] = None
    bank_prov_name: Optional[str] = None
    holder_cert_no: Optional[str] = None
    holder_name: Optional[str] = None
