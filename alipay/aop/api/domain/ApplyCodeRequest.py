#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApplyCodeRequest(AlipayModel):
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    context_data: Optional[str] = None
    logo_url: Optional[str] = None
