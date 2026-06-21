#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ClientInfo import ClientInfo
from alipay.aop.api.domain.LocationInfo import LocationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenDataServiceQueryModel(AlipayModel):
    client_info: Optional[ClientInfo] = None
    limit_size: Optional[str] = None
    location_info: Optional[LocationInfo] = None
    query: Optional[str] = None
    scene_code: Optional[str] = None
    search_id: Optional[str] = None
    session_id: Optional[str] = None
    start_num: Optional[str] = None
    user_id: Optional[str] = None
