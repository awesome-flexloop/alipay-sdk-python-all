#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeUnifiedsettleQueryModel(AlipayModel):
    order_id: Optional[str] = None
    order_sync_id: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    product_code: Optional[str] = None
