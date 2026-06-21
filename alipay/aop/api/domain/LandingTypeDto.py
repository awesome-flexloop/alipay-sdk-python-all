#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LandingActDto import LandingActDto
from alipay.aop.api.domain.VideoInfo import VideoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LandingTypeDto(AlipayModel):
    aggregated_info_list: Optional[str] = None
    landing_act: Optional[List[LandingActDto]] = None
    landing_id: Optional[str] = None
    landing_level: Optional[str] = None
    landing_name: Optional[str] = None
    landing_type: Optional[str] = None
    landing_url: Optional[str] = None
    pic_info_list: Optional[str] = None
    product_videos: Optional[List[VideoInfo]] = None
