#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehicleIovData(AlipayModel):
    iov_desc: Optional[str] = None
    iov_timestamp: Optional[str] = None
    iov_type: Optional[str] = None
    iov_unit: Optional[str] = None
    iov_value: Optional[str] = None
