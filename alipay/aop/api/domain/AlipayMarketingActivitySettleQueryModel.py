#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivitySettleQueryModel(AlipayModel):
    activity_id: Optional[str] = None
    order_no: Optional[str] = None
    settle_no: Optional[str] = None
