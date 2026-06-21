#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContentPoiData import ContentPoiData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelContentCreateModel(AlipayModel):
    author: Optional[str] = None
    category_code: Optional[str] = None
    category_name: Optional[str] = None
    content: Optional[str] = None
    content_id: Optional[str] = None
    cover: Optional[str] = None
    detail_url: Optional[str] = None
    image_list: Optional[str] = None
    modified_date: Optional[str] = None
    poi_list: Optional[List[ContentPoiData]] = None
    publish_date: Optional[str] = None
    tag_list: Optional[str] = None
    title: Optional[str] = None
