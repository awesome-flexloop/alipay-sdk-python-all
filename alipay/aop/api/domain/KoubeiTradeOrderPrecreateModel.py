#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeOrderPrecreateModel(AlipayModel):
    biz_type: Optional[str] = None
    out_order_no: Optional[str] = None
    request_id: Optional[str] = None
    shop_id: Optional[str] = None
