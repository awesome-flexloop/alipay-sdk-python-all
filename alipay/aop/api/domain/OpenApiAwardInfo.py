#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiAwardInfo(AlipayModel):
    current_award: Optional[str] = None
    detail_list: Optional[str] = None
    total_award: Optional[str] = None
