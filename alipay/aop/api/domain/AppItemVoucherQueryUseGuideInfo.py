#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemMiniAppQueryUseGuideInfo import AppItemMiniAppQueryUseGuideInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemVoucherQueryUseGuideInfo(AlipayModel):
    app_item_mini_app_use_guide_info: Optional[AppItemMiniAppQueryUseGuideInfo] = None
    use_guide_mode: Optional[str] = None
