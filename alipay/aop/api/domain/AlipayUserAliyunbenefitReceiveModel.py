#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAliyunbenefitReceiveModel(AlipayModel):
    biz_date: Optional[str] = None
    ext_json: Optional[str] = None
    item_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    price_strategy: Optional[str] = None
    user_id: Optional[str] = None
    verify_point: Optional[str] = None
