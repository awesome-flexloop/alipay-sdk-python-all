#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApeSearchContext(AlipayModel):
    city_code: Optional[str] = None
    client_env: Optional[str] = None
    device_id: Optional[str] = None
    expose_item_list: Optional[str] = None
    filter_condition: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    size: Optional[str] = None
    sort_type: Optional[str] = None
    start_index: Optional[str] = None
