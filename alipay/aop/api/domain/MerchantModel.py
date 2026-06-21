#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantModel(AlipayModel):
    alias_name: Optional[str] = None
    contact_name: Optional[str] = None
    contact_number: Optional[str] = None
    name: Optional[str] = None
    pid: Optional[str] = None
