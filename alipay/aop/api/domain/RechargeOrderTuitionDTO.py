#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InstalmentPlanTuitionDTO import InstalmentPlanTuitionDTO
from alipay.aop.api.domain.RechargeConfigTuitionDTO import RechargeConfigTuitionDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RechargeOrderTuitionDTO(AlipayModel):
    create_time: Optional[str] = None
    finished_periods: Optional[str] = None
    order_id: Optional[str] = None
    partner_id: Optional[str] = None
    periods: Optional[str] = None
    plans: Optional[List[InstalmentPlanTuitionDTO]] = None
    recharge_config: Optional[RechargeConfigTuitionDTO] = None
    refund_type: Optional[str] = None
    smid: Optional[str] = None
    status: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
    user_display_name: Optional[str] = None
    user_id: Optional[str] = None
    user_open_id: Optional[str] = None
