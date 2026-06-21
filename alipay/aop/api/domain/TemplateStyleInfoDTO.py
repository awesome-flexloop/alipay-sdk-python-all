#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateStyleInfoDTO(AlipayModel):
    background_id: Optional[str] = None
    banner_img_id: Optional[str] = None
    banner_url: Optional[str] = None
    bg_color: Optional[str] = None
    brand_name: Optional[str] = None
    card_show_name: Optional[str] = None
    color: Optional[str] = None
    column_info_layout: Optional[str] = None
    feature_descriptions: Optional[str] = None
    front_image_enable: Optional[str] = None
    front_text_list_enable: Optional[str] = None
    logo_id: Optional[str] = None
    slogan: Optional[str] = None
    slogan_img_id: Optional[str] = None
