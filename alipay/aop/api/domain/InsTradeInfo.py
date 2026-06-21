#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsTradeInfo(AlipayModel):
    product_no: Optional[str] = None
    trade_biz_id: Optional[str] = None
