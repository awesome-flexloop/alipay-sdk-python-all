#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodInvoiceCancelModel(AlipayModel):
    invoice_id: Optional[str] = None
    invoice_no: Optional[str] = None
    operator: Optional[str] = None
    operator_type: Optional[str] = None
    settle_ip_role_id: Optional[str] = None
