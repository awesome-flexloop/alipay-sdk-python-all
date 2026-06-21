#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AoiInfoDTO(AlipayModel):
    aoi_name: Optional[str] = None
    aoi_tag: Optional[str] = None
    circle_detail_url: Optional[str] = None
    tribe_id: Optional[str] = None
