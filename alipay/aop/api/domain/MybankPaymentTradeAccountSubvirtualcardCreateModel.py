#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeAccountSubvirtualcardCreateModel(AlipayModel):
    member_id: Optional[str] = None
    prim_card_name: Optional[str] = None
    prim_card_no: Optional[str] = None
