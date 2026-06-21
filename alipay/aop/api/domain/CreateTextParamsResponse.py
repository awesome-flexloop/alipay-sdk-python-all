#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreateTextParamsResponse(AlipayModel):
    push_bailingual_flag: Optional[str] = None
