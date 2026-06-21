#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskDeviceinfoQueryModel(AlipayModel):
    channel_id: Optional[str] = None
    phone_number: Optional[str] = None
