#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AppItemOutItemInfo import AppItemOutItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableAppItemInfo(AlipayModel):
    app_item_out_item_info: Optional[AppItemOutItemInfo] = None
    item_id: Optional[str] = None
