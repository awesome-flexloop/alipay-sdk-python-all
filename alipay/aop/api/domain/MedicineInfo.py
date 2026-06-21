#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicineInfo(AlipayModel):
    consumed_time: Optional[str] = None
    medicine_name: Optional[str] = None
    medicine_num: Optional[str] = None
    medicine_verified: Optional[str] = None
