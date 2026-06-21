#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringBookShopbooknotableSyncModel(AlipayModel):
    out_shop_id: Optional[str] = None
    refuse_time: Optional[str] = None
    shop_id: Optional[str] = None
    sync_timestamp: Optional[str] = None
