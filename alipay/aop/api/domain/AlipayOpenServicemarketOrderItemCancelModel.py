#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenServicemarketOrderItemCancelModel(AlipayModel):
    cancel_reason: Optional[str] = None
    commodity_order_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    shop_id: Optional[str] = None
