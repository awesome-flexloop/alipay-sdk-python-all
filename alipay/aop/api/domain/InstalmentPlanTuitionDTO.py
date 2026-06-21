#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstalmentPlanTuitionDTO(AlipayModel):
    amount: Optional[str] = None
    biz_time: Optional[str] = None
    order_id: Optional[str] = None
    partner_id: Optional[str] = None
    plan_open_id: Optional[str] = None
    schedule_time: Optional[str] = None
    serial_no: Optional[str] = None
    smid: Optional[str] = None
    status: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
