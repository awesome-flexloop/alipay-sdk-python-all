#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ObcInvoiceApplyLineRequest import ObcInvoiceApplyLineRequest
from alipay.aop.api.domain.ObcInvoiceIssuerRequest import ObcInvoiceIssuerRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseInvoiceApplyModel(AlipayModel):
    biz_no: Optional[str] = None
    biz_type: Optional[str] = None
    buyer: Optional[ObcInvoiceIssuerRequest] = None
    creator_id: Optional[str] = None
    currency_code: Optional[str] = None
    finance_remarks: Optional[str] = None
    invoice_amount: Optional[str] = None
    invoice_remarks: Optional[str] = None
    objects: Optional[List[ObcInvoiceApplyLineRequest]] = None
    remarks: Optional[str] = None
    seller_inst_id: Optional[str] = None
