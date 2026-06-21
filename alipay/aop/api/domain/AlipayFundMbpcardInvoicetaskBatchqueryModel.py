#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundMbpcardInvoicetaskBatchqueryModel(AlipayModel):
    begin_date: Optional[str] = None
    biz_scene: Optional[str] = None
    end_date: Optional[str] = None
    invoice_task_status: Optional[str] = None
    merchant_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    product_code: Optional[str] = None
