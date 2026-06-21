#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleInfo(AlipayModel):
    bitmap: Optional[str] = None
    date: Optional[str] = None
