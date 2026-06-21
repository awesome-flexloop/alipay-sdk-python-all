#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OuterPlan(AlipayModel):
    budget: Optional[str] = None
    budget_over_status: Optional[str] = None
    charge_type: Optional[str] = None
    end_date: Optional[str] = None
    extend_info: Optional[str] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    plan_outer_id: Optional[str] = None
    plan_status: Optional[str] = None
    principal_id: Optional[str] = None
    sell_mode: Optional[str] = None
    start_date: Optional[str] = None
    time_schema: Optional[str] = None
    user_id: Optional[str] = None
