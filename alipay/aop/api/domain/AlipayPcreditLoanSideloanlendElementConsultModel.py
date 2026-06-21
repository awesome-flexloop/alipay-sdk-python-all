#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanSideloanlendElementConsultModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    extension: Optional[str] = None
    loan_type: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
