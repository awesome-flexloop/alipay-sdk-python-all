#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcAutoinvoiceResultReceiveModel(AlipayModel):
    biz_product: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    fail_code: Optional[str] = None
    fail_message: Optional[str] = None
    invoice_result: Optional[str] = None
    out_biz_no: Optional[str] = None
    trade_no: Optional[str] = None
