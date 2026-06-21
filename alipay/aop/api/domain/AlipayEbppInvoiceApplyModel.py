#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InvoiceApplyOpenModel import InvoiceApplyOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceApplyModel(AlipayModel):
    action: Optional[str] = None
    apply_from: Optional[str] = None
    invoice_apply_model: Optional[InvoiceApplyOpenModel] = None
    m_short_name: Optional[str] = None
    open_id: Optional[str] = None
    sub_m_short_name: Optional[str] = None
    user_id: Optional[str] = None
