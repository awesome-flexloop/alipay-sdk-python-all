#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BoxOrderStatusInfo(AlipayModel):
    data: Optional[str] = None
    ext_info: Optional[str] = None
    gmt_modified: Optional[str] = None
    item_id: Optional[str] = None
    latest_status: Optional[str] = None
