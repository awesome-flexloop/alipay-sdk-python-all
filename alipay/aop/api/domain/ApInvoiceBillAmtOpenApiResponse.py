#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApBillAmtOpenApiResponse import ApBillAmtOpenApiResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApInvoiceBillAmtOpenApiResponse(AlipayModel):
    ap_bill_amt_list: Optional[List[ApBillAmtOpenApiResponse]] = None
    invoice_id: Optional[str] = None
