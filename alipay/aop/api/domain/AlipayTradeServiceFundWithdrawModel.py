#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeServiceFundWithdrawModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    amount: Optional[str] = None
    biz_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    sub_biz_type: Optional[str] = None
    withdraw_account_name: Optional[str] = None
    withdraw_account_no: Optional[str] = None
    withdraw_bank_branch_code: Optional[str] = None
    withdraw_bank_inst_id: Optional[str] = None
    withdraw_card_type: Optional[str] = None
