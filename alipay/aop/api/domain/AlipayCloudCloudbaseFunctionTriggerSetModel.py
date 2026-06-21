#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Schedule import Schedule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseFunctionTriggerSetModel(AlipayModel):
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    function_name: Optional[str] = None
    schedules: Optional[List[Schedule]] = None
    trigger_name: Optional[str] = None
    type: Optional[str] = None
