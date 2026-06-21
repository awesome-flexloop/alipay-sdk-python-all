#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceBaseInfo import InvoiceBaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundMbpcardInvoiceprocessSubmitModel(AlipayModel):
    biz_scene: Optional[str] = None
    invoice_list: Optional[List[InvoiceBaseInfo]] = None
    merchant_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    task_id_list: Optional[str] = None
