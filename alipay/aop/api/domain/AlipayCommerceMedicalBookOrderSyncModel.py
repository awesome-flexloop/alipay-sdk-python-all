#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BookOrderDetailVO import BookOrderDetailVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalBookOrderSyncModel(AlipayModel):
    book_order_detail: Optional[BookOrderDetailVO] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
