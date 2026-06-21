#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinanceBankAccountInfo(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    bank_address: Optional[str] = None
    bank_city: Optional[str] = None
    bank_id: Optional[str] = None
    bank_province: Optional[str] = None
    branch_id: Optional[str] = None
    branch_name: Optional[str] = None
    currency: Optional[str] = None
    swift_code: Optional[str] = None
