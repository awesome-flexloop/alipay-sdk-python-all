#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AggregationInstance(AlipayModel):
    aggr_id: Optional[str] = None
    biz_no: Optional[str] = None
    gmt_active: Optional[str] = None
    gmt_expire: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    out_id: Optional[str] = None
    user_id: Optional[str] = None
