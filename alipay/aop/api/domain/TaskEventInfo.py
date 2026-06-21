#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskEventInfo(AlipayModel):
    task_event_id: Optional[str] = None
    task_event_type: Optional[str] = None
