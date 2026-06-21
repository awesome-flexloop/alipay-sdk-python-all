#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NoInvoicePayOrder(AlipayModel):
    bill_no: Optional[str] = None
    ip_role_id: Optional[str] = None
    operator: Optional[str] = None
