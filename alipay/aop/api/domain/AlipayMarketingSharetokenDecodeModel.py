#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingSharetokenDecodeModel(AlipayModel):
    code_type: Optional[str] = None
    ext_data: Optional[str] = None
    token: Optional[str] = None
