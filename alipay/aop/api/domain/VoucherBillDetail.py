#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherBillDetail(AlipayModel):
    amount: Optional[str] = None
    biz_type: Optional[str] = None
    gmt_create: Optional[str] = None
    partner_id: Optional[str] = None
    partner_name: Optional[str] = None
    status: Optional[str] = None
    trade_no: Optional[str] = None
