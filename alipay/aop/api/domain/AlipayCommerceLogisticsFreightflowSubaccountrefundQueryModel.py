#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowSubaccountrefundQueryModel(AlipayModel):
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    partner_id: Optional[str] = None
    trans_no: Optional[str] = None
