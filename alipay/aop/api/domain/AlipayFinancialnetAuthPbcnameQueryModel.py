#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthPbcnameQueryModel(AlipayModel):
    bank_code: Optional[str] = None
    branch_name: Optional[str] = None
    city: Optional[str] = None
    exact: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    provice: Optional[str] = None
