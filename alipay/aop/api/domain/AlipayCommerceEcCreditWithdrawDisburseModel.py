#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditWithdrawApplyInfo import CreditWithdrawApplyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcCreditWithdrawDisburseModel(AlipayModel):
    credit_withdraw_apply_info_list: Optional[List[CreditWithdrawApplyInfo]] = None
    enterprise_id: Optional[str] = None
    trans_amount: Optional[str] = None
    trans_serial_no: Optional[str] = None
    trans_time: Optional[str] = None
