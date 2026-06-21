#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotVendingmachineProfileQueryModel(AlipayModel):
    biz_tid: Optional[str] = None
    goods_code: Optional[str] = None
    pid: Optional[str] = None
    search_data_list: Optional[str] = None
    search_data_type: Optional[str] = None
    time_interval: Optional[str] = None
