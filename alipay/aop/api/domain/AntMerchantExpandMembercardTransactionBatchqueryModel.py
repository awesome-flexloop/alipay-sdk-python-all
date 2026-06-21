#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandMembercardTransactionBatchqueryModel(AlipayModel):
    biz_type: Optional[str] = None
    end_time: Optional[str] = None
    member_product_id: Optional[str] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
    user_id: Optional[str] = None
