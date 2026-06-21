#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NSalesSubActivity(AlipayModel):
    end_time: Optional[str] = None
    fulfill_amount: Optional[str] = None
    fulfill_status: Optional[str] = None
    period_no: Optional[str] = None
    refer_trade_count: Optional[str] = None
    refer_trade_days: Optional[str] = None
    start_time: Optional[str] = None
    sub_activity_id: Optional[str] = None
    sub_activity_status: Optional[str] = None
    target_trade_count: Optional[str] = None
    target_trade_days: Optional[str] = None
