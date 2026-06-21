#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcInvoiceresultConsumeQueryModel(AlipayModel):
    enterprise_id: Optional[str] = None
    invoice_apply_id: Optional[str] = None
    outer_apply_id: Optional[str] = None
