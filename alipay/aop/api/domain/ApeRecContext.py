#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApeRecContext(AlipayModel):
    black_index_list: Optional[str] = None
    cate: Optional[str] = None
    city_code: Optional[str] = None
    client_env: Optional[str] = None
    current_item_id: Optional[str] = None
    device_id: Optional[str] = None
    landing_item_list: Optional[str] = None
    latitude: Optional[str] = None
    lbs_distance: Optional[str] = None
    longitude: Optional[str] = None
    other_index_list: Optional[str] = None
    select_id_list: Optional[str] = None
    tags: Optional[str] = None
