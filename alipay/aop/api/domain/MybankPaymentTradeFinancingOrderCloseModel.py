#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeFinancingOrderCloseModel(AlipayModel):
    ext_info: Optional[str] = None
    ext_partner: Optional[str] = None
    order_no: Optional[str] = None
    order_type: Optional[str] = None
    request_no: Optional[str] = None
    request_time: Optional[str] = None
    tnt_inst_id: Optional[str] = None
