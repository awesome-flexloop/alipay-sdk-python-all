#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItapResponsePayload(AlipayModel):
    result: Optional[str] = None
    result_code: Optional[str] = None
    result_msg: Optional[str] = None
