#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PayUserInfoDTO import PayUserInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FdsPayFundItemDTO(AlipayModel):
    amount: Optional[str] = None
    fund_biz_info: Optional[str] = None
    fund_item_id: Optional[str] = None
    gmt_pay: Optional[str] = None
    memo: Optional[str] = None
    payee_user_info: Optional[PayUserInfoDTO] = None
    payer_user_info: Optional[PayUserInfoDTO] = None
    status: Optional[str] = None
