#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderLogisticsInformation(AlipayModel):
    detail: Optional[str] = None
    express_company: Optional[str] = None
    has_matched: Optional[str] = None
    status: Optional[str] = None
    status_desc: Optional[str] = None
    tracking_no: Optional[str] = None
