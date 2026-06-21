#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceTitleBatchqueryModel(AlipayModel):
    end_invoice_date: Optional[str] = None
    expense_status_list: Optional[str] = None
    invoice_kind_list: Optional[str] = None
    limit_size: Optional[str] = None
    page_num: Optional[str] = None
    start_invoice_date: Optional[str] = None
    title_name: Optional[str] = None
