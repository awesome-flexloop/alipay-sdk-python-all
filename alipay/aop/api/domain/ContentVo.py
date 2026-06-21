#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentVo(AlipayModel):
    card_content: Optional[str] = None
    card_title: Optional[str] = None
    card_type: Optional[str] = None
    cover_image_file_id: Optional[str] = None
    cover_image_url: Optional[str] = None
    custom_data_content: Optional[str] = None
    custom_data_type: Optional[str] = None
    duration: Optional[str] = None
    file_id: Optional[str] = None
    text: Optional[str] = None
    url: Optional[str] = None
    url_title: Optional[str] = None
