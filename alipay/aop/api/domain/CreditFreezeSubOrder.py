#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditFreezeSubOrder(AlipayModel):
    credit_amount: Optional[str] = None
    ext_info: Optional[str] = None
    fulfill_cutoff_time: Optional[str] = None
    goods_amount: Optional[str] = None
    goods_name: Optional[str] = None
    sub_out_order_no: Optional[str] = None
