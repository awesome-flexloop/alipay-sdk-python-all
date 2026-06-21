#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MarketTargetConfiguration import MarketTargetConfiguration
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdcampaignPlanCreateormodifyModel(AlipayModel):
    budget: Optional[str] = None
    charge_type: Optional[str] = None
    end_date: Optional[str] = None
    market_target_code: Optional[str] = None
    market_target_config: Optional[MarketTargetConfiguration] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    plan_unlimited_budget_switch: Optional[str] = None
    principal_tag: Optional[str] = None
    rtb_freeze_order_id: Optional[str] = None
    start_date: Optional[str] = None
    time_schema: Optional[str] = None
