#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundMbpcardInvoiceprocessBatchqueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    merchant_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    process_status: Optional[str] = None
    product_code: Optional[str] = None
