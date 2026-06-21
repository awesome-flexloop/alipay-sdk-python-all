#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInstserviceOrderCreateModel(AlipayModel):
    bill_key: Optional[str] = None
    biz_type: Optional[str] = None
    extend: Optional[str] = None
    flow_id: Optional[str] = None
    flow_time: Optional[str] = None
    inst: Optional[str] = None
    open_id: Optional[str] = None
    operation: Optional[str] = None
    partner_name: Optional[str] = None
    product_id: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_id: Optional[str] = None
