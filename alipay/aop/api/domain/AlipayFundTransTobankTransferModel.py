#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransTobankTransferModel(AlipayModel):
    amount: Optional[str] = None
    memo: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_account_name: Optional[str] = None
    payee_account_type: Optional[str] = None
    payee_bank_code: Optional[str] = None
    payee_card_no: Optional[str] = None
    payee_inst_branch_name: Optional[str] = None
    payee_inst_city: Optional[str] = None
    payee_inst_name: Optional[str] = None
    payee_inst_province: Optional[str] = None
    payer_real_name: Optional[str] = None
    remark: Optional[str] = None
    time_liness: Optional[str] = None
