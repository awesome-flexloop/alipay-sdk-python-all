#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderlistQueryModel(AlipayModel):
    gmt_create_end: Optional[str] = None
    gmt_create_start: Optional[str] = None
    order_status_list: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    sort_order: Optional[str] = None
