#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenPayResultModule import OpenPayResultModule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenPayResult(AlipayModel):
    modules: Optional[List[OpenPayResultModule]] = None
