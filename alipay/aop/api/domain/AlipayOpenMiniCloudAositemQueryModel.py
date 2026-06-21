#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniCloudAositemQueryModel(AlipayModel):
    aggregation_field: Optional[str] = None
    cate: Optional[str] = None
    city_code: Optional[str] = None
    client_env: Optional[str] = None
    device_id: Optional[str] = None
    ext_rep_filed: Optional[str] = None
    filters: Optional[str] = None
    item_id_list: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    orders: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    project_id: Optional[str] = None
    query: Optional[str] = None
    tags: Optional[str] = None
    user_id: Optional[str] = None
    user_id_type: Optional[str] = None
