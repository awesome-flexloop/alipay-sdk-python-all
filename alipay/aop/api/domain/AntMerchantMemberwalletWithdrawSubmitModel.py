#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantMemberwalletWithdrawSubmitModel(AlipayModel):
    member_wallet_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    wallet_id: Optional[str] = None
    withdraw_amount: Optional[str] = None
