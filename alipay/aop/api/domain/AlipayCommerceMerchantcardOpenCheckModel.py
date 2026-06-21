#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardOpenCheckModel(AlipayModel):
    card_types: Optional[str] = None
    mcc_code: Optional[str] = None
    need_auth: Optional[str] = None
    pid: Optional[str] = None
