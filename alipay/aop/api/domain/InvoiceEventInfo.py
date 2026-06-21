#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceEventInfo(AlipayModel):
    invoice_amount: Optional[str] = None
    out_biz_no: Optional[str] = None
    process_id: Optional[str] = None
    process_status: Optional[str] = None
    task_id_list: Optional[str] = None
