#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherTimeRule(AlipayModel):
    days: Optional[str] = None
    end_time: Optional[str] = None
    start_time: Optional[str] = None
    time_type: Optional[str] = None
