#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseInvoiceReverseModel(AlipayModel):
    biz_no: Optional[str] = None
    biz_type: Optional[str] = None
    creator_id: Optional[str] = None
    invoice_id: Optional[str] = None
    reason: Optional[str] = None
    remarks: Optional[str] = None
