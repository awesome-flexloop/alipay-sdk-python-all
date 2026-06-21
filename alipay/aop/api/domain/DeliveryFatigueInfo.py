#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryFatigueContent import DeliveryFatigueContent
from alipay.aop.api.domain.StrategyGroupFatigue import StrategyGroupFatigue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryFatigueInfo(AlipayModel):
    content_fatigue: Optional[DeliveryFatigueContent] = None
    scm: Optional[str] = None
    strategy_group_fatigue: Optional[List[StrategyGroupFatigue]] = None
    ucdp_fatigue_info: Optional[str] = None
