#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherMiniAppUseGuideInfo(AlipayModel):
    mini_app_service_codes: Optional[str] = None
    mini_app_url: Optional[str] = None
