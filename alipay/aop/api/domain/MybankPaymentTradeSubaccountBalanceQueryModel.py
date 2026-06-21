#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeSubaccountBalanceQueryModel(AlipayModel):
    scene_code: Optional[str] = None
    sub_card_no: Optional[str] = None
