#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UpdateCodeRequest(AlipayModel):
    action: Optional[str] = None
    biz_id: Optional[str] = None
    code_token: Optional[str] = None
    context_data: Optional[str] = None
