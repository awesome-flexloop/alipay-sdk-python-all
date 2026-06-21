#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineMarketingAiplayfieldbusPayorderCheckModel(AlipayModel):
    biz_id: Optional[str] = None
    item_id: Optional[str] = None
    merchant_exts: Optional[str] = None
    open_id: Optional[str] = None
    request_id: Optional[str] = None
    sku_id: Optional[str] = None
    user_id: Optional[str] = None
