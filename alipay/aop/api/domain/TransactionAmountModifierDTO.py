#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TransactionAmountDTO import TransactionAmountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransactionAmountModifierDTO(AlipayModel):
    amount: Optional[TransactionAmountDTO] = None
    description: Optional[str] = None
    type: Optional[str] = None
