#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UnfreezeOrderDetail(AlipayModel):
    alipay_order_no: Optional[str] = None
    create_time: Optional[str] = None
    memo: Optional[str] = None
    merchant_order_no: Optional[str] = None
    modified_time: Optional[str] = None
    order_amount: Optional[str] = None
    order_status: Optional[str] = None
    unfreeze_amount: Optional[str] = None
