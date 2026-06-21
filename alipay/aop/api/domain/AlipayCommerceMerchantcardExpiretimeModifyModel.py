#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardExpiretimeModifyModel(AlipayModel):
    card_id: Optional[str] = None
    expand_expire_time: Optional[str] = None
    expand_reason: Optional[str] = None
