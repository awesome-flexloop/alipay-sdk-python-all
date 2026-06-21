#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BkAgentReqInfoDTO(AlipayModel):
    acq_code: Optional[str] = None
    device_type: Optional[str] = None
    location: Optional[str] = None
    merch_code: Optional[str] = None
    serial_num: Optional[str] = None
