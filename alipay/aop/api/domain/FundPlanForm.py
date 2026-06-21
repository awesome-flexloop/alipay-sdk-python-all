#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundPlanForm(AlipayModel):
    amount: Optional[str] = None
    calendar_type: Optional[str] = None
    date: Optional[str] = None
    incremental_amount: Optional[str] = None
    out_biz_no: Optional[str] = None
    plan_mode: Optional[str] = None
    plan_times: Optional[str] = None
    remark: Optional[str] = None
