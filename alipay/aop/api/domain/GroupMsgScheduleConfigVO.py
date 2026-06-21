#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupMsgScheduleConfigVO(AlipayModel):
    cron_time: Optional[str] = None
    cron_unit: Optional[str] = None
    cron_value: Optional[str] = None
    end_time: Optional[str] = None
    start_time: Optional[str] = None
