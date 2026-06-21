#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankActivityTimeInfo(AlipayModel):
    begin_time: Optional[str] = None
    end_time: Optional[str] = None
    time_period_list: Optional[str] = None
    week_day_list: Optional[str] = None
