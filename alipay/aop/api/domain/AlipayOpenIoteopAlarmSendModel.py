#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIoteopAlarmSendModel(AlipayModel):
    alarm_rule_id: Optional[str] = None
    content: Optional[str] = None
    sequence_diagram_id: Optional[str] = None
