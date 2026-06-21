#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPointDetail(AlipayModel):
    biz_group_no: Optional[str] = None
    gmt_create: Optional[str] = None
    id: Optional[str] = None
    in_out_type: Optional[str] = None
    order_id: Optional[str] = None
    point: Optional[str] = None
    trans_memo: Optional[str] = None
