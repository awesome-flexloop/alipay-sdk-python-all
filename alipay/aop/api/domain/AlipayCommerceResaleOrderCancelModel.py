#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceResaleOrderCancelModel(AlipayModel):
    open_id: Optional[str] = None
    out_order_id: Optional[str] = None
    reason_code: Optional[str] = None
    user_id: Optional[str] = None
