#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemModifyOutItemInfo import AppItemModifyOutItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableModifyAppItemInfo(AlipayModel):
    app_item_out_item_info: Optional[AppItemModifyOutItemInfo] = None
    item_id: Optional[str] = None
