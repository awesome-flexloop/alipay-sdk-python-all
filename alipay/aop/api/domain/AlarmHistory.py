#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlarmHistory(AlipayModel):
    alarm_level: Optional[str] = None
    alarm_time: Optional[str] = None
    duration: Optional[str] = None
    id: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    recover_time: Optional[str] = None
    rule_id: Optional[str] = None
    rule_name: Optional[str] = None
    total: Optional[str] = None
    trigger_content: Optional[str] = None
