#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardOrderCloseModel(AlipayModel):
    card_id: Optional[str] = None
    damages_cash: Optional[str] = None
    deduction_type: Optional[str] = None
    open_id: Optional[str] = None
    total_cash: Optional[str] = None
    user_id: Optional[str] = None
