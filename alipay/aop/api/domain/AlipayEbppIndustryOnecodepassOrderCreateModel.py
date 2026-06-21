#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryOnecodepassOrderCreateModel(AlipayModel):
    org_code: Optional[str] = None
    out_trade_no: Optional[str] = None
    qr_code: Optional[str] = None
    seller_id: Optional[str] = None
    subject: Optional[str] = None
    timeout_express: Optional[str] = None
    total_amount: Optional[str] = None
