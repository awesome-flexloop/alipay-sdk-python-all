#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlarmTimeConfig import AlarmTimeConfig
from alipay.aop.api.domain.AlarmTrigger import AlarmTrigger
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlarmRule(AlipayModel):
    alarm_level: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    open: Optional[str] = None
    time_config: Optional[AlarmTimeConfig] = None
    trigger_condition: Optional[str] = None
    triggers: Optional[List[AlarmTrigger]] = None
