#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtcCorpInvoiceList(AlipayModel):
    buyer_name: Optional[str] = None
    failed_reason: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_make_time: Optional[str] = None
    invoice_num: Optional[str] = None
    invoice_oss_url: Optional[str] = None
    invoice_status: Optional[str] = None
    invoice_type: Optional[str] = None
    total_amount: Optional[str] = None
    total_tax_amount: Optional[str] = None
