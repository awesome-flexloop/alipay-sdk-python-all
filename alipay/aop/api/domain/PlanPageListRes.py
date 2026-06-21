#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MarketTargetConfiguration import MarketTargetConfiguration
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlanPageListRes(AlipayModel):
    budget: Optional[str] = None
    charge_type: Optional[str] = None
    end_date: Optional[str] = None
    gmt_modified: Optional[str] = None
    market_target_code: Optional[str] = None
    market_target_config: Optional[MarketTargetConfiguration] = None
    market_target_name: Optional[str] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    plan_status: Optional[str] = None
    plan_unlimited_budget_switch: Optional[str] = None
    principal_id: Optional[str] = None
    scene_code: Optional[str] = None
    sell_mode: Optional[str] = None
    start_date: Optional[str] = None
    sub_status: Optional[str] = None
    time_schema: Optional[str] = None
