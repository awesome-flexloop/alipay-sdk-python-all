#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalCardExchangeQueryModel(AlipayModel):
    card_no: Optional[str] = None
    member_code: Optional[str] = None
    phone: Optional[str] = None
