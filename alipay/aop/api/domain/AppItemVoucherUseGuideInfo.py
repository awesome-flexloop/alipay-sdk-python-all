#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemMiniAppUseGuideInfo import AppItemMiniAppUseGuideInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherUseGuideInfo(AlipayModel):
    app_item_mini_app_use_guide_info: Optional[AppItemMiniAppUseGuideInfo] = None
    use_guide_mode: Optional[str] = None
