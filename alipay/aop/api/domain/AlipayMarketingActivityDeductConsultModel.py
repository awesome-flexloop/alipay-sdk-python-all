#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityDeductConsultModel(AlipayModel):
    available_app_id: Optional[str] = None
    mini_trace_info: Optional[str] = None
    order_amount: Optional[str] = None
