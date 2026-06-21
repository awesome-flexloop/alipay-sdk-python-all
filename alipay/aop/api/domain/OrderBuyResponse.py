#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PayInfoResponse import PayInfoResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderBuyResponse(AlipayModel):
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    pay_info_response: Optional[PayInfoResponse] = None
