#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoucherAvailableOutItemInfo import VoucherAvailableOutItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableItemInfo(AlipayModel):
    item_id: Optional[str] = None
    out_item_info: Optional[List[VoucherAvailableOutItemInfo]] = None
