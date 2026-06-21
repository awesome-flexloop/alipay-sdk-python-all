#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TimePeriodConfig import TimePeriodConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PreOrderConfigInfo(AlipayModel):
    pre_order_status: Optional[str] = None
    time_before: Optional[str] = None
    time_period_config_list: Optional[List[TimePeriodConfig]] = None
