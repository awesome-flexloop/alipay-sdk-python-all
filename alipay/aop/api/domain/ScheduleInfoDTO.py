#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CalendarInfoDTO import CalendarInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleInfoDTO(AlipayModel):
    begin_time: Optional[str] = None
    calendar_info: Optional[CalendarInfoDTO] = None
    end_time: Optional[str] = None
    interval: Optional[str] = None
    point_time: Optional[str] = None
    schedule_type: Optional[str] = None
