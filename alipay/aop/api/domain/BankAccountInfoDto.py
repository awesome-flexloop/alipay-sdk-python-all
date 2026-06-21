#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BankAccountInfoDto(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    bank_branch_name: Optional[str] = None
    bank_code: Optional[str] = None
    company_name: Optional[str] = None
    currency_code: Optional[str] = None
    ou_code: Optional[str] = None
