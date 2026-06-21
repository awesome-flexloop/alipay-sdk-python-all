#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderHistoryQueryModel(AlipayModel):
    create_time_end: Optional[str] = None
    create_time_start: Optional[str] = None
    modify_time_end: Optional[str] = None
    modify_time_start: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    shop_id_list: Optional[str] = None
