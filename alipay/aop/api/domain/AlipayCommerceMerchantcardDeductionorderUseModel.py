#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardDeductionorderUseModel(AlipayModel):
    biz_id: Optional[str] = None
    card_id: Optional[str] = None
    count: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    shop_id: Optional[str] = None
    use_desc: Optional[str] = None
    user_id: Optional[str] = None
