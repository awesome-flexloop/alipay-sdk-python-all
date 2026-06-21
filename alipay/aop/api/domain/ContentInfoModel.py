#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ContentExtInfoModel import ContentExtInfoModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentInfoModel(AlipayModel):
    booth: Optional[str] = None
    content_id_str: Optional[str] = None
    ext_info: Optional[ContentExtInfoModel] = None
    link_url: Optional[str] = None
    logo: Optional[str] = None
    receive_status: Optional[str] = None
    scene: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
    touch_point: Optional[str] = None
