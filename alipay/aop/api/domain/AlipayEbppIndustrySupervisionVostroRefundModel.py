#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySupervisionVostroRefundModel(AlipayModel):
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    org_order_no: Optional[str] = None
    out_trade_no: Optional[str] = None
