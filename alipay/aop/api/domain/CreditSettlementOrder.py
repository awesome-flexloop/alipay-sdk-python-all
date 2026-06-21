#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditSettlementOrder(AlipayModel):
    credit_biz_order_id: Optional[str] = None
    origin_amount: Optional[str] = None
    settle_amount: Optional[str] = None
    target_order: Optional[str] = None
