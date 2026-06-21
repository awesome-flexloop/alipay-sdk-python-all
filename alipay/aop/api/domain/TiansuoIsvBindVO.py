#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TiansuoIsvBindVO(AlipayModel):
    business_license_no: Optional[str] = None
    isv_pid: Optional[str] = None
    operation: Optional[str] = None
