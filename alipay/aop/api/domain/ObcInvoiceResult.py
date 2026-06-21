#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObcInvoiceResult(AlipayModel):
    currency: Optional[str] = None
    download_url: Optional[str] = None
    id: Optional[str] = None
    invoice_amt: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_status: Optional[str] = None
    red_flag: Optional[str] = None
    redeem_amt: Optional[str] = None
