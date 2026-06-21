#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataScenicSyncModel(AlipayModel):
    code_value: Optional[str] = None
    isv_name: Optional[str] = None
    isv_scenic_address: Optional[str] = None
    isv_scenic_name: Optional[str] = None
    outer_id: Optional[str] = None
    scenic_app_id: Optional[str] = None
    scenic_id: Optional[str] = None
