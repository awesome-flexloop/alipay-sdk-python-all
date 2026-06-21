#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdMaterialResultDTO(AlipayModel):
    height: Optional[str] = None
    index: Optional[str] = None
    material_type: Optional[str] = None
    mt_signature: Optional[str] = None
    play_time: Optional[str] = None
    url: Optional[str] = None
    width: Optional[str] = None
