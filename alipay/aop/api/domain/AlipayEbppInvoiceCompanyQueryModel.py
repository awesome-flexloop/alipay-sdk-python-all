#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceCompanyQueryModel(AlipayModel):
    payee_register_no: Optional[str] = None
    register_id: Optional[str] = None
