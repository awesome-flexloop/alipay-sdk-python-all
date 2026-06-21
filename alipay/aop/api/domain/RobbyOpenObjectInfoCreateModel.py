#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ObjectFieldInfo import ObjectFieldInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RobbyOpenObjectInfoCreateModel(AlipayModel):
    biz_object_field_info: Optional[List[ObjectFieldInfo]] = None
    biz_object_library_no: Optional[str] = None
    biz_object_name: Optional[str] = None
    biz_object_no: Optional[str] = None
