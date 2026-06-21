#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SerialInfo(AlipayModel):
    claim_result: Optional[str] = None
    reject_reason: Optional[str] = None
    serial_number: Optional[str] = None
