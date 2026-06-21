#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantApplyPerformRecordInfo(AlipayModel):
    apply_order_id: Optional[str] = None
    id: Optional[str] = None
    merchant_id: Optional[str] = None
    result: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
