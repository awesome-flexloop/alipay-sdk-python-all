#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAmpeDevicemodelModifyModel(AlipayModel):
    hardware_params: Optional[str] = None
    model_id: Optional[str] = None
    model_name: Optional[str] = None
    model_no: Optional[str] = None
    product_id: Optional[str] = None
    scene_code: Optional[str] = None
