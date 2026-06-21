#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettleDetailResponse(AlipayModel):
    amount: Optional[str] = None
    id: Optional[str] = None
    rate: Optional[str] = None
    settle_order_id: Optional[str] = None
    settle_time: Optional[str] = None
    trans_in_account: Optional[str] = None
