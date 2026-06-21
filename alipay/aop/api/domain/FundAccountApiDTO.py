#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TransInCardInfo import TransInCardInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundAccountApiDTO(AlipayModel):
    account_book_id: Optional[str] = None
    account_card_info: Optional[TransInCardInfo] = None
    available_amount: Optional[str] = None
    enable_status: Optional[str] = None
    scene: Optional[str] = None
