#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainTradeCancelModel(AlipayModel):
    buyer: Optional[Member] = None
    channel: Optional[str] = None
    ext_data: Optional[str] = None
    out_order_no: Optional[str] = None
    request_id: Optional[str] = None
    sale_pd_code: Optional[str] = None
    seller: Optional[Member] = None
    trade_type: Optional[str] = None
