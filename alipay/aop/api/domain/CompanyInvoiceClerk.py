#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyInvoiceClerk(AlipayModel):
    clerk_cert_no: Optional[str] = None
    clerk_name: Optional[str] = None
    clerk_no: Optional[str] = None
