#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyQrcodeCreateModel(AlipayModel):
    bank_card_category: Optional[str] = None
    beneficiary_account: Optional[str] = None
    beneficiary_name: Optional[str] = None
    deposit_bank: Optional[str] = None
    deposit_bank_cnaps_code: Optional[str] = None
    head_bank_cnaps_code: Optional[str] = None
    invalid_date: Optional[str] = None
    order_amt: Optional[str] = None
    order_no: Optional[str] = None
