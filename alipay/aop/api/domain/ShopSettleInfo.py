#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ShopBankCard import ShopBankCard
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopSettleInfo(AlipayModel):
    account: Optional[str] = None
    account_type: Optional[str] = None
    bank_cards: Optional[ShopBankCard] = None
    payee_account_no: Optional[str] = None
    payee_identity_back_pic: Optional[str] = None
    payee_identity_front_pic: Optional[str] = None
    shop_front_pic: Optional[str] = None
    type: Optional[str] = None
