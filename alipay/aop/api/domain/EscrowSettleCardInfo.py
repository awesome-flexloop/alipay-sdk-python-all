#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EscrowSettleCardInfo(AlipayModel):
    account_name: Optional[str] = None
    bank_code: Optional[str] = None
    bank_name: Optional[str] = None
    branch_address: Optional[str] = None
    branch_name: Optional[str] = None
    card_no: Optional[str] = None
    card_type: Optional[str] = None
    pbc_bank_code: Optional[str] = None
