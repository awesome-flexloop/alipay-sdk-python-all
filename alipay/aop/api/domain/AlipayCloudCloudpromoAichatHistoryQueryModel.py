#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoAichatHistoryQueryModel(AlipayModel):
    customer_id: Optional[str] = None
    greater_request_id: Optional[str] = None
    less_request_id: Optional[str] = None
    num: Optional[str] = None
    page: Optional[str] = None
    scene_id: Optional[str] = None
    source_id: Optional[str] = None
