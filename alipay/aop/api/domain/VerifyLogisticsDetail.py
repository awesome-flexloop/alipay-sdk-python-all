#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VerifyLogisticsDetail(AlipayModel):
    check_phone_no: Optional[str] = None
    logistics_code: Optional[str] = None
    logistics_company: Optional[str] = None
    tracking_number: Optional[str] = None
