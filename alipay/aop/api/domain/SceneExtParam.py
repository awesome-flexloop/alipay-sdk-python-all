#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneExtParam(AlipayModel):
    apply_reason: Optional[str] = None
    contract_no: Optional[str] = None
    discountamt: Optional[str] = None
    firstpayamt: Optional[str] = None
    interestrate: Optional[str] = None
    lastpayamt: Optional[str] = None
    monthpayamt: Optional[str] = None
    remark: Optional[str] = None
