#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsRightsOrderRefundModel(AlipayModel):
    biz_order_id: Optional[str] = None
    item_id: Optional[str] = None
    open_id: Optional[str] = None
    refund_reason: Optional[str] = None
    user_id: Optional[str] = None
