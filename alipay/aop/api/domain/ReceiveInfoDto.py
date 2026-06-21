#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiveInfoDto(AlipayModel):
    address: Optional[str] = None
    postcode: Optional[str] = None
    receive: Optional[str] = None
    telephone: Optional[str] = None
