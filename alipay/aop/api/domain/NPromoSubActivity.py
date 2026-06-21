#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NPromoSubActivity(AlipayModel):
    advanceable_time: Optional[str] = None
    end_time: Optional[str] = None
    period_no: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    sub_activity_id: Optional[str] = None
    target_trade_counts: Optional[str] = None
    target_trade_days: Optional[str] = None
