#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpReportQueryModel(AlipayModel):
    order_no: Optional[str] = None
    report_type: Optional[str] = None
