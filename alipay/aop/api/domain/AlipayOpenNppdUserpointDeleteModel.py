#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenNppdUserpointDeleteModel(AlipayModel):
    benefit_id: Optional[str] = None
    deducted_date: Optional[str] = None
    item_list: Optional[str] = None
    lm_order_id: Optional[str] = None
    merchant_code: Optional[str] = None
    merchant_exts: Optional[str] = None
    open_id: Optional[str] = None
    point: Optional[str] = None
    request_id: Optional[str] = None
    user_id: Optional[str] = None
