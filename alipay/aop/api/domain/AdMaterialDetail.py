#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdMaterialDetail(AlipayModel):
    duration: Optional[str] = None
    height: Optional[str] = None
    material_type: Optional[str] = None
    material_value: Optional[str] = None
    size: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    upload_time: Optional[str] = None
    user_material_lib_id: Optional[str] = None
    width: Optional[str] = None
