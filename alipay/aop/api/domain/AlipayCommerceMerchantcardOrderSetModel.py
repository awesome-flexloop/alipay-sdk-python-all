#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardOrderSetModel(AlipayModel):
    cancel_period_list: Optional[str] = None
    card_id: Optional[str] = None
    open_id: Optional[str] = None
    operation_type: Optional[str] = None
    user_id: Optional[str] = None
