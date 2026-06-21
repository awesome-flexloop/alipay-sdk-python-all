#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreFunddsAccountWitnessModifyModel(AlipayModel):
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    product_code: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
