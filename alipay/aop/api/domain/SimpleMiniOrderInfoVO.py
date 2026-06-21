#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SimpleMiniOrderInfoVO(AlipayModel):
    create_time: Optional[str] = None
    modified_time: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    order_price: Optional[str] = None
    order_status: Optional[str] = None
    out_order_id: Optional[str] = None
    title: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
