#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceTruspleLoanscenedatapushSubmitModel(AlipayModel):
    currency: Optional[str] = None
    loan_amount: Optional[str] = None
    login_id: Optional[str] = None
    memo: Optional[str] = None
    out_biz_id: Optional[str] = None
    receiver_account_no: Optional[str] = None
    receiver_bank_code: Optional[str] = None
    receiver_name: Optional[str] = None
    request_id: Optional[str] = None
