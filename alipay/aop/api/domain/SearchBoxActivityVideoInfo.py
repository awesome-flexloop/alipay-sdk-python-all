#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBoxActivityVideoInfo(AlipayModel):
    video_btn_text: Optional[str] = None
    video_coverimg_id: Optional[str] = None
    video_sub_title: Optional[str] = None
    video_title: Optional[str] = None
