#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPayBankInfo(AlipayModel):
    rent_acct_name: Optional[str] = None
    rent_bank_code: Optional[str] = None
    rent_bank_name: Optional[str] = None
    rent_card_num: Optional[str] = None
