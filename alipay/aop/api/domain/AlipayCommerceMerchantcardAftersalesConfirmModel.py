#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardAftersalesConfirmModel(AlipayModel):
    aftersales_id: Optional[str] = None
    damages_cash: Optional[str] = None
    refund_cash: Optional[str] = None
