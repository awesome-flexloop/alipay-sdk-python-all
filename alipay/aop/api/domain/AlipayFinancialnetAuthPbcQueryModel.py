#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthPbcQueryModel(AlipayModel):
    bank_code: Optional[str] = None
    branch_name: Optional[str] = None
    ext_info: Optional[str] = None
