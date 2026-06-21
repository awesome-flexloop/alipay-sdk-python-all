#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantMemberwalletRechargeCreateModel(AlipayModel):
    benefit_amount: Optional[str] = None
    benefit_validate_date: Optional[str] = None
    member_wallet_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    principal_amount: Optional[str] = None
    validate_date: Optional[str] = None
    wallet_id: Optional[str] = None
