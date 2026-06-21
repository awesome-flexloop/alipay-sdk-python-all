#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AmpeExpressQueryResponse(AlipayModel):
    code: Optional[str] = None
    count: Optional[str] = None
    message: Optional[str] = None
