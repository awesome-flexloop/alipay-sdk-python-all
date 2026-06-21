#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanSideloansignAgreementPullModel(AlipayModel):
    agreement_type: Optional[str] = None
    alipay_user_id: Optional[str] = None
    credit_type: Optional[str] = None
    extension: Optional[str] = None
    fund_supplier_code: Optional[str] = None
    fund_supplier_code_list: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
    sub_credit_type: Optional[str] = None
