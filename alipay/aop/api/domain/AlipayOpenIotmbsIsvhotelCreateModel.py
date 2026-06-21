#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsIsvhotelCreateModel(AlipayModel):
    appid: Optional[str] = None
    area_code: Optional[str] = None
    project_addr: Optional[str] = None
    project_flag: Optional[str] = None
    project_id: Optional[str] = None
    project_name: Optional[str] = None
    shop_id: Optional[str] = None
    solution: Optional[str] = None
