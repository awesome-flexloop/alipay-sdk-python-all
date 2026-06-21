#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceAuditInfo(AlipayModel):
    invoice_audit_remark: Optional[str] = None
    invoice_audit_status: Optional[str] = None
    invoice_id: Optional[str] = None
    invoice_out_no: Optional[str] = None
