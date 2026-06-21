#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BookTime import BookTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringBookShopbooktableSyncModel(AlipayModel):
    book_time: Optional[List[BookTime]] = None
    out_shop_id: Optional[str] = None
    shop_id: Optional[str] = None
    sync_timestamp: Optional[str] = None
