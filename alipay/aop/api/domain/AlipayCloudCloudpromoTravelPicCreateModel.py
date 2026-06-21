#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoTravelPicCreateModel(AlipayModel):
    footer_title: Optional[str] = None
    logo: Optional[str] = None
    pic_1: Optional[str] = None
    pic_2: Optional[str] = None
    pic_3: Optional[str] = None
    pic_4: Optional[str] = None
    share_desc: Optional[str] = None
    template_id: Optional[str] = None
    text_1: Optional[str] = None
    text_2: Optional[str] = None
    text_3: Optional[str] = None
    text_4: Optional[str] = None
