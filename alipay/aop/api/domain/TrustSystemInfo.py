#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChargeSystemInfo import ChargeSystemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrustSystemInfo(AlipayModel):
    adjustable: Optional[str] = None
    charge_system_info: Optional[ChargeSystemInfo] = None
    system_status: Optional[str] = None
    system_type: Optional[str] = None
