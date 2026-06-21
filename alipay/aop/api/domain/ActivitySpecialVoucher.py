#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivitySpecialVoucher(AlipayModel):
    floor_amount: Optional[str] = None
    goods_name: Optional[str] = None
    origin_amount: Optional[str] = None
    special_amount: Optional[str] = None
