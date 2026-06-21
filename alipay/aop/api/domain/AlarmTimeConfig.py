#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlarmTimeConfig(AlipayModel):
    from: Optional[str] = None
    time_type: Optional[str] = None
    to: Optional[str] = None
    weeks: Optional[str] = None
