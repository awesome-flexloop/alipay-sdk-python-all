#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PersonnalBankAccountInfo(AlipayModel):
    personal_bank_account_mobile: Optional[str] = None
    personal_bank_card_no: Optional[str] = None
    personal_bank_holder_certno: Optional[str] = None
    personal_bank_holder_name: Optional[str] = None
