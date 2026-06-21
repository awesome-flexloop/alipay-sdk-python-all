#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecialAccountInfo(AlipayModel):
    bank_acc_name: Optional[str] = None
    card_bank: Optional[str] = None
    card_branch: Optional[str] = None
    card_deposit: Optional[str] = None
    card_location: Optional[str] = None
    card_no: Optional[str] = None
    total_amount: Optional[str] = None
