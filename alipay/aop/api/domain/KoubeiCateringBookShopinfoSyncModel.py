#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringBookShopinfoSyncModel(AlipayModel):
    book_keep_time: Optional[str] = None
    book_text: Optional[str] = None
    max_book_time: Optional[str] = None
    max_box_num: Optional[str] = None
    min_book_num: Optional[str] = None
    min_book_time: Optional[str] = None
    min_box_num: Optional[str] = None
    out_shop_id: Optional[str] = None
    remark_flag: Optional[str] = None
    shop_id: Optional[str] = None
    shop_state: Optional[str] = None
    support_box: Optional[str] = None
    support_quick_book: Optional[str] = None
    sync_timestamp: Optional[str] = None
