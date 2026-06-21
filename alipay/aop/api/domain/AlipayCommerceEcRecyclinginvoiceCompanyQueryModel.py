#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceCompanyQueryModel(AlipayModel):
    tax_no: Optional[str] = None
    update_check_info: Optional[str] = None
