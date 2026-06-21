#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanSideloansignApplyQuerystatusModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    credit_apply_no: Optional[str] = None
    extension: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
