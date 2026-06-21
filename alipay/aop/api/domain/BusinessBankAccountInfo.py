#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessBankAccountInfo(AlipayModel):
    business_bank_account_name: Optional[str] = None
    business_bank_card_no: Optional[str] = None
    business_bank_name: Optional[str] = None
    business_bank_sub: Optional[str] = None
