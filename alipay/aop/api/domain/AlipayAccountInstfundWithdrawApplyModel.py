#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountInstfundWithdrawApplyModel(AlipayModel):
    bank_card_name: Optional[str] = None
    bank_card_no: Optional[str] = None
    bank_code: Optional[str] = None
    debit_account_no: Optional[str] = None
    debit_amount: Optional[str] = None
    debit_currency: Optional[str] = None
    debit_user_id: Optional[str] = None
    memo: Optional[str] = None
    out_biz_no: Optional[str] = None
