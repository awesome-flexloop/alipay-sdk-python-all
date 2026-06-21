#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopBankCard import ShopBankCard
from alipay.aop.api.domain.ShopSettleInfo import ShopSettleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAstoreshopSettleAddModel(AlipayModel):
    bank_cards: Optional[ShopBankCard] = None
    fund_proofs_pic: Optional[str] = None
    fund_type: Optional[str] = None
    legal_back_pic: Optional[str] = None
    legal_front_pic: Optional[str] = None
    license_pic: Optional[str] = None
    promise: Optional[str] = None
    settle_infos: Optional[List[ShopSettleInfo]] = None
    shop_id: Optional[str] = None
