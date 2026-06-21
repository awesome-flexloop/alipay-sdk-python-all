#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrivateChargingSetting(AlipayModel):
    cycle_mode: Optional[str] = None
    end_time: Optional[str] = None
    mode: Optional[str] = None
    reservation_flag: Optional[str] = None
    start_time: Optional[str] = None
    strategy: Optional[str] = None
