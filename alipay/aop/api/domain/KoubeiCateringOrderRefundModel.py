#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderRefundModel(AlipayModel):
    amount: Optional[str] = None
    ext_info: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    reason: Optional[str] = None
    request_id: Optional[str] = None
