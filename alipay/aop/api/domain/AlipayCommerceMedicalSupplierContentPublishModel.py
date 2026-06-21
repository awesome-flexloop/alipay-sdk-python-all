#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MediaInfo import MediaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalSupplierContentPublishModel(AlipayModel):
    author: Optional[str] = None
    biz_content_id: Optional[str] = None
    content: Optional[str] = None
    media_info_list: Optional[List[MediaInfo]] = None
    original_link: Optional[str] = None
    owner_id: Optional[str] = None
    owner_type: Optional[str] = None
    permission_status: Optional[str] = None
    publish_date: Optional[str] = None
    source: Optional[str] = None
    summary: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
