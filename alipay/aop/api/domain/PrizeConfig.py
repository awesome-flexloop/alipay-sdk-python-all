#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CountControlConfig import CountControlConfig
from alipay.aop.api.domain.PrizePriceStrategy import PrizePriceStrategy
from alipay.aop.api.domain.PrizeValidPeriod import PrizeValidPeriod
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeConfig(AlipayModel):
    amount: Optional[str] = None
    budget_type: Optional[str] = None
    count_control_config: Optional[List[CountControlConfig]] = None
    ext_properties: Optional[str] = None
    gmt_begin: Optional[str] = None
    gmt_end: Optional[str] = None
    owner: Optional[str] = None
    platform_type: Optional[str] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
    prize_price_strategy: Optional[PrizePriceStrategy] = None
    prize_type: Optional[str] = None
    remain_amount: Optional[str] = None
    status: Optional[str] = None
    valid_period: Optional[PrizeValidPeriod] = None
