#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleOrderBaseInfo(AlipayModel):
    assess_amount: Optional[str] = None
    estimate_result_id: Optional[str] = None
    merchant_order_no: Optional[str] = None
    order_create_time: Optional[str] = None
    order_status: Optional[str] = None
    pre_assess_amount: Optional[str] = None
