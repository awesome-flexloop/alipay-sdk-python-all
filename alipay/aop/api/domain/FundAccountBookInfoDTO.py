#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundAccountBookInfoDTO(AlipayModel):
    account_book_id: Optional[str] = None
    available_amount: Optional[str] = None
    card_no: Optional[str] = None
    type: Optional[str] = None
