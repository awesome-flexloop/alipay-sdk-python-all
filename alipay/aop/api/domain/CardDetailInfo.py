#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardDetailInfo(AlipayModel):
    balance: Optional[str] = None
    card_bg_image: Optional[str] = None
    card_logo: Optional[str] = None
    card_name: Optional[str] = None
    card_no: Optional[str] = None
    origin_amount: Optional[str] = None
    valid_end_date: Optional[str] = None
    valid_start_date: Optional[str] = None
