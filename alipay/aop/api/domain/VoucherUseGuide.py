#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUseGuide(AlipayModel):
    mini_app_id: Optional[str] = None
    mini_app_path: Optional[str] = None
    mini_app_use_guide: Optional[str] = None
    offline_code_use_guide: Optional[str] = None
    service_codes: Optional[str] = None
