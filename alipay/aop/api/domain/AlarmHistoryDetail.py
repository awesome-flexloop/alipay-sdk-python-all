#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlarmHistoryDetail(AlipayModel):
    alarm_content: Optional[str] = None
    alarm_time: Optional[str] = None
    history_id: Optional[str] = None
    rule_id: Optional[str] = None
