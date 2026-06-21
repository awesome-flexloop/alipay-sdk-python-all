#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetPointOrderCreateModel(AlipayModel):
    memo: Optional[str] = None
    merchant_order_no: Optional[str] = None
    order_time: Optional[str] = None
    point_count: Optional[str] = None
    user_symbol: Optional[str] = None
    user_symbol_type: Optional[str] = None
