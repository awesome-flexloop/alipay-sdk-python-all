#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderTax(AlipayModel):
    tax_amount: Optional[str] = None
    tax_project_code: Optional[str] = None
    tax_project_name: Optional[str] = None
