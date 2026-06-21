#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LandingTypeDto import LandingTypeDto
from alipay.aop.api.domain.VideoInfo import VideoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceProductLandinginfoCreateormodifyModel(AlipayModel):
    item_id: Optional[str] = None
    landing: Optional[List[LandingTypeDto]] = None
    out_item_id: Optional[str] = None
    video_info_list: Optional[List[VideoInfo]] = None
