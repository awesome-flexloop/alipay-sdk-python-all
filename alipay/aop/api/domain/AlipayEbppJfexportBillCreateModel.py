#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppJfexportBillCreateModel(AlipayModel):
    amount: Optional[str] = None
    bill_key: Optional[str] = None
    biz_type: Optional[str] = None
    cache_key: Optional[str] = None
    charge_inst: Optional[str] = None
    extend_field: Optional[str] = None
    merchant_order_no: Optional[str] = None
    sub_biz_type: Optional[str] = None
    unique_id: Optional[str] = None
