#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InputScheduleTime import InputScheduleTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceCloudbusSchedualtasktimeAddModel(AlipayModel):
    app_version: Optional[str] = None
    bus_od_pid: Optional[str] = None
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    line_info: Optional[List[InputScheduleTime]] = None
    partner_id: Optional[str] = None
    task_name: Optional[str] = None
