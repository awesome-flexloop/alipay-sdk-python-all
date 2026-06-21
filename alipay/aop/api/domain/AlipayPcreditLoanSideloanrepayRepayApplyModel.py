#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanSideloanrepayRepayApplyModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    apply_repay_amount: Optional[str] = None
    extension: Optional[str] = None
    loan_apply_no_list: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
    repay_apply_no: Optional[str] = None
    repayment_scene: Optional[str] = None
