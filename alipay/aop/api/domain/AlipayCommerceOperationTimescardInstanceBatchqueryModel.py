#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationTimescardInstanceBatchqueryModel(AlipayModel):
    isv_partner_id: Optional[str] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    partner_id: Optional[str] = None
    scene_code: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
