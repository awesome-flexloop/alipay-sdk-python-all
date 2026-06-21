#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankCouponAvailableTime(AlipayModel):
    absolutely_begin_time: Optional[str] = None
    absolutely_end_time: Optional[str] = None
    relative_available_time: Optional[str] = None
    relative_begin_time_type: Optional[str] = None
    time_type: Optional[str] = None
