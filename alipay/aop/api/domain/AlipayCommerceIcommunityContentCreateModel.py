#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IcommunityContentLocationInfo import IcommunityContentLocationInfo
from alipay.aop.api.domain.IcommunityContentMediaInfo import IcommunityContentMediaInfo
from alipay.aop.api.domain.IcommunityContentUrlIndex import IcommunityContentUrlIndex
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIcommunityContentCreateModel(AlipayModel):
    content_create_biz_scene: Optional[str] = None
    content_link_group_ids: Optional[str] = None
    content_media_info: Optional[List[IcommunityContentMediaInfo]] = None
    content_publish_ip: Optional[str] = None
    content_text: Optional[str] = None
    content_title: Optional[str] = None
    content_type: Optional[str] = None
    location_info: Optional[IcommunityContentLocationInfo] = None
    out_content_id: Optional[str] = None
    province_name: Optional[str] = None
    publish_time: Optional[str] = None
    publisher_id: Optional[str] = None
    topic_id_list: Optional[str] = None
    url_info_list: Optional[List[IcommunityContentUrlIndex]] = None
