#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceItemOrderInfo(AlipayModel):
    bill_end_time: Optional[str] = None
    bill_start_time: Optional[str] = None
    patient_name: Optional[str] = None
