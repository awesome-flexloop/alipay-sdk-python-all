#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniCloudAoshintQueryModel(AlipayModel):
    city_code: Optional[str] = None
    client_env: Optional[str] = None
    device_id: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    project_id: Optional[str] = None
    size: Optional[str] = None
    sort_type: Optional[str] = None
    user_id: Optional[str] = None
    user_id_type: Optional[str] = None
