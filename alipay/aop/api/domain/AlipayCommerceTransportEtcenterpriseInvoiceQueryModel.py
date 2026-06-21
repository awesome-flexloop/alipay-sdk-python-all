#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcenterpriseInvoiceQueryModel(AlipayModel):
    corp_id: Optional[str] = None
    invoice_status: Optional[str] = None
    month: Optional[str] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    user_id: Optional[str] = None
    waybill_no: Optional[str] = None
    year: Optional[str] = None
