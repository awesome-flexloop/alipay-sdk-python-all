#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskPrizeInfo(AlipayModel):
    prize_id: Optional[str] = None
    prize_template_id: Optional[str] = None
    prize_type: Optional[str] = None
    task_event_id: Optional[str] = None
    task_event_type: Optional[str] = None
