#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSchoolcontentModifyModel(AlipayModel):
    auto_bind: Optional[str] = None
    carrier_app_id: Optional[str] = None
    carrier_source_url: Optional[str] = None
    content_id: Optional[str] = None
    detail_url: Optional[str] = None
    display_style: Optional[str] = None
    image_data: Optional[str] = None
    out_content_id: Optional[str] = None
    school_name: Optional[str] = None
    service_ids: Optional[str] = None
    source_type: Optional[str] = None
    text_data: Optional[str] = None
    video_data: Optional[str] = None
