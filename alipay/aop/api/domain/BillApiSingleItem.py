#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillApiSingleItem(AlipayModel):
    biz_in_no: Optional[str] = None
    biz_state_desc: Optional[str] = None
    category_name: Optional[str] = None
    consume_fee: Optional[str] = None
    consume_title: Optional[str] = None
    gmt_create: Optional[str] = None
    opposite_name: Optional[str] = None
    stat_fee: Optional[str] = None
    stat_type: Optional[str] = None
