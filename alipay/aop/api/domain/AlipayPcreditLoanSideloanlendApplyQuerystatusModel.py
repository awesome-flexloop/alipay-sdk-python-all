#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanSideloanlendApplyQuerystatusModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    loan_apply_no: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
