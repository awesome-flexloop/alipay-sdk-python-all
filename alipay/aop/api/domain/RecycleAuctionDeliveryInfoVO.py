#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleAuctionDeliveryInfoVO(AlipayModel):
    logistics_bill_no: Optional[str] = None
    logistics_platform: Optional[str] = None
    logistics_status: Optional[str] = None
