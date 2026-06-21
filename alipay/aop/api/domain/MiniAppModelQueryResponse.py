#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppModelQueryResponse(AlipayModel):
    model_type: Optional[str] = None
    records: Optional[str] = None
