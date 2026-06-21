#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PointInstruction(AlipayModel):
    action_type: Optional[str] = None
    point_amount: Optional[str] = None
    point_type: Optional[str] = None
    reason: Optional[str] = None
    status: Optional[str] = None
    task_name: Optional[str] = None
    time: Optional[str] = None
