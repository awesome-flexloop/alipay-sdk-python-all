#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpPackSubscribeModel(AlipayModel):
    customer_id: Optional[str] = None
    end_date: Optional[str] = None
    pack_type: Optional[str] = None
    quota: Optional[str] = None
    report_amount: Optional[str] = None
    start_date: Optional[str] = None
