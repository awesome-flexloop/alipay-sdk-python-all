#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundMbpcardInvoiceprocessQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    merchant_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    process_id: Optional[str] = None
    product_code: Optional[str] = None
