#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ParticipantBizParam(AlipayModel):
    account_book_id: Optional[str] = None
    agreement_no: Optional[str] = None
    fund_ratio: Optional[str] = None
    fund_type: Optional[str] = None
    sub_merchant_id: Optional[str] = None
    sub_merchant_id_type: Optional[str] = None
    user_wallet_id: Optional[str] = None
