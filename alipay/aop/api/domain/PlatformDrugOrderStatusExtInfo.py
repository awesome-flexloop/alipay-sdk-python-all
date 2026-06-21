#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlatformDrugOrderStatusExtInfo(AlipayModel):
    gmt_refund: Optional[str] = None
    logistics_company: Optional[str] = None
    logistics_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_reason: Optional[str] = None
