#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationUserPointExchangeModel(AlipayModel):
    benefit_id: Optional[str] = None
    biz_time: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    open_id: Optional[str] = None
    point: Optional[str] = None
    request_id: Optional[str] = None
    scene_code: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
