#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcTcnInvoiceapplyModifyModel(AlipayModel):
    apply_id: Optional[str] = None
    apply_status: Optional[str] = None
    failed_reason: Optional[str] = None
    logistics_company_code: Optional[str] = None
    logistics_no: Optional[str] = None
