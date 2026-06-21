#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecItemInfo(AlipayModel):
    area_code: Optional[str] = None
    biz_type: Optional[str] = None
    description: Optional[str] = None
    ext_info: Optional[str] = None
    icon: Optional[str] = None
    item_code: Optional[str] = None
    item_id: Optional[str] = None
    name: Optional[str] = None
    service_code: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None
