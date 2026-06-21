#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlarmInfo import AlarmInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryGovWeatheralarmSyncModel(AlipayModel):
    alarm_list: Optional[List[AlarmInfo]] = None
    source: Optional[str] = None
