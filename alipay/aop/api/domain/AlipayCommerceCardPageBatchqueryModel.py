#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCardPageBatchqueryModel(AlipayModel):
    card_id: Optional[str] = None
    card_name: Optional[str] = None
    card_status: Optional[str] = None
    merchant_pid: Optional[str] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    user_id: Optional[str] = None
