#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.QYBMapInfo import QYBMapInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinEquityInfo(AlipayModel):
    end_time: Optional[str] = None
    equity_code: Optional[str] = None
    equity_num: Optional[str] = None
    equity_type: Optional[str] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    verification_info: Optional[QYBMapInfo] = None
