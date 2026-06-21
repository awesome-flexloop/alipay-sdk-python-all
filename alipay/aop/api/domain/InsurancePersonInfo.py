#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsurancePersonInfo(AlipayModel):
    card_code: Optional[str] = None
    card_type: Optional[str] = None
    contact_info: Optional[str] = None
    name: Optional[str] = None
