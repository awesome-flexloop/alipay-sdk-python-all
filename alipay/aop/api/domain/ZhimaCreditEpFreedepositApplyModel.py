#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpFreedepositApplyModel(AlipayModel):
    merchant_order_no: Optional[str] = None
    merchant_url: Optional[str] = None
    order_no: Optional[str] = None
