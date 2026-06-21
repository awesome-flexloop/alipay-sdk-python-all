#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApeContentItem(AlipayModel):
    author_fans: Optional[str] = None
    author_id: Optional[str] = None
    author_level: Optional[str] = None
    author_name: Optional[str] = None
    cate: Optional[str] = None
    cate_cnt: Optional[str] = None
    collect_cnt: Optional[str] = None
    collection: Optional[str] = None
    comment_cnt: Optional[str] = None
    content: Optional[str] = None
    copyright_end: Optional[str] = None
    copyright_start: Optional[str] = None
    create_time: Optional[str] = None
    current_price: Optional[str] = None
    detail_pic_num: Optional[str] = None
    expire_time: Optional[str] = None
    id: Optional[str] = None
    key_word: Optional[str] = None
    location_tag: Optional[str] = None
    mini_app_id: Optional[str] = None
    pic_url: Optional[str] = None
    praise_cnt: Optional[str] = None
    pub_time: Optional[str] = None
    rating: Optional[str] = None
    related_goods_ids: Optional[str] = None
    row_type: Optional[str] = None
    share_cnt: Optional[str] = None
    source_id: Optional[str] = None
    status: Optional[str] = None
    tags: Optional[str] = None
    title: Optional[str] = None
    topic_tag: Optional[str] = None
    type: Optional[str] = None
    update_time: Optional[str] = None
    video_duration: Optional[str] = None
    video_url: Optional[str] = None
