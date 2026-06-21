#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardAmountDetailVO(AlipayModel):
    amount: Optional[str] = None
    card_holder_name: Optional[str] = None
    out_bank_card_no: Optional[str] = None
    out_bank_inst_id: Optional[str] = None
    out_bank_name: Optional[str] = None
