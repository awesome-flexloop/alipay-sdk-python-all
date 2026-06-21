#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TopicItem import TopicItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicTopicModifyModel(AlipayModel):
    img_url: Optional[str] = None
    link_type: Optional[str] = None
    link_url: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
    topic_id: Optional[str] = None
    topic_items: Optional[TopicItem] = None
