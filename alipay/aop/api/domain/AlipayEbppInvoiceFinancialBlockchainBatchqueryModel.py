#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceFinancialBlockchainBatchqueryModel(AlipayModel):
    cert_no_hash: Optional[str] = None
    cert_type: Optional[str] = None
    current_page: Optional[str] = None
    invoice_kind: Optional[str] = None
    page_size: Optional[str] = None
