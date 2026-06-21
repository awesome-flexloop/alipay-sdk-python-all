#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GrantBankCard(AlipayModel):
    bank_card_id: Optional[str] = None
    bank_code: Optional[str] = None
    bank_name: Optional[str] = None
    show_card_no: Optional[str] = None
