#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemAbsoluteQueryPeriodInfo(AlipayModel):
    valid_begin_time: Optional[str] = None
    valid_end_time: Optional[str] = None
