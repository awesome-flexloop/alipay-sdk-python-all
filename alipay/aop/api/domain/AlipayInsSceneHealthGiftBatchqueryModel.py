#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneHealthGiftBatchqueryModel(AlipayModel):
    biz_type_list: Optional[str] = None
    end_time: Optional[str] = None
    open_id: Optional[str] = None
    operation_list: Optional[str] = None
    product_group_biz_type_list: Optional[str] = None
    source: Optional[str] = None
    start_time: Optional[str] = None
    user_id: Optional[str] = None
