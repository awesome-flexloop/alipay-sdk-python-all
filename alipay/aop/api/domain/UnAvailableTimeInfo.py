#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UnAvailableTimeInfo(AlipayModel):
    from_date: Optional[str] = None
    to_date: Optional[str] = None
