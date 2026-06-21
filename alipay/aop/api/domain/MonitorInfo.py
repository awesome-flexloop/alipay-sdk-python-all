#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MonitorInfo(AlipayModel):
    monitor_account_name: Optional[str] = None
    monitor_account_no: Optional[str] = None
    monitor_bank_code: Optional[str] = None
