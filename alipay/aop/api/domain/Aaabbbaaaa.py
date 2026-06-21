#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AddressInfo import AddressInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Aaabbbaaaa(AlipayModel):
    aaaa: Optional[AddressInfo] = None
    bbbb: Optional[str] = None
