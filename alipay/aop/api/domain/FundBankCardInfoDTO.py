#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundBankCardInfoDTO(AlipayModel):
    bank_card_no: Optional[str] = None
    bank_name: Optional[str] = None
    inst_account_name: Optional[str] = None
    inst_id: Optional[str] = None
