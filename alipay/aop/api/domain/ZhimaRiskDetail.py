#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaRiskDetail(AlipayModel):
    data_type: Optional[str] = None
    extendinfo: Optional[str] = None
    risk_code: Optional[str] = None
    risk_type: Optional[str] = None
    settlement: Optional[str] = None
    statement: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
    update: Optional[str] = None
