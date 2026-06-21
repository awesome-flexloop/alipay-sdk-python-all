#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BookInfoModify import BookInfoModify
from alipay.aop.api.domain.QueueInfoModify import QueueInfoModify
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringServiceOrderModifyModel(AlipayModel):
    book_info: Optional[BookInfoModify] = None
    order_no: Optional[str] = None
    order_state: Optional[str] = None
    order_sub_state: Optional[str] = None
    order_type: Optional[str] = None
    out_order_no: Optional[str] = None
    queue_info: Optional[QueueInfoModify] = None
    refuse_reason: Optional[str] = None
    refuse_type: Optional[str] = None
    sync_timestamp: Optional[str] = None
    sync_type: Optional[str] = None
