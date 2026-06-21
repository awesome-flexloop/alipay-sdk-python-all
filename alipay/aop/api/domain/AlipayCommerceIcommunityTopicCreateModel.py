#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIcommunityTopicCreateModel(AlipayModel):
    out_request_id: Optional[str] = None
    topic_avatar: Optional[str] = None
    topic_background_image: Optional[str] = None
    topic_create_biz_scene: Optional[str] = None
    topic_creator_id: Optional[str] = None
    topic_desc: Optional[str] = None
    topic_link_group_ids: Optional[str] = None
    topic_name: Optional[str] = None
