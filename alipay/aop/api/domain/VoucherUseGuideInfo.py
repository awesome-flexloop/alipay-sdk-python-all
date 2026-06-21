#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherMiniAppUseGuideInfo import VoucherMiniAppUseGuideInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUseGuideInfo(AlipayModel):
    mini_app_use_guide_info: Optional[VoucherMiniAppUseGuideInfo] = None
    use_guide_mode: Optional[str] = None
    use_url: Optional[str] = None
