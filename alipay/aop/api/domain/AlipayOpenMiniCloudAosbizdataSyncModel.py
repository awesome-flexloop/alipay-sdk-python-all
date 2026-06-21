#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AosDataItem import AosDataItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniCloudAosbizdataSyncModel(AlipayModel):
    app_token: Optional[str] = None
    data: Optional[List[AosDataItem]] = None
    id_type: Optional[str] = None
    ops: Optional[str] = None
    ops_timestamp: Optional[str] = None
    type: Optional[str] = None
