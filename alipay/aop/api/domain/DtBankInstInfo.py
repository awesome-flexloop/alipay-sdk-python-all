#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankInstInfo(AlipayModel):
    bank_card_type_list: Optional[str] = None
    bank_name: Optional[str] = None
