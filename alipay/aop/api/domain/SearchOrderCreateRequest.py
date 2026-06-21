#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SearchBaseItems import SearchBaseItems
from alipay.aop.api.domain.SearchBrandItems import SearchBrandItems
from alipay.aop.api.domain.SearchServiceItems import SearchServiceItems
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchOrderCreateRequest(AlipayModel):
    access_mode: Optional[str] = None
    access_type: Optional[str] = None
    action: Optional[str] = None
    app_name: Optional[str] = None
    appid: Optional[str] = None
    base_items: Optional[SearchBaseItems] = None
    biz_id: Optional[str] = None
    brand_down_grade: Optional[str] = None
    brand_items: Optional[SearchBrandItems] = None
    create_type: Optional[str] = None
    data_key: Optional[str] = None
    descprise: Optional[str] = None
    is_draft: Optional[str] = None
    key_words: Optional[str] = None
    online_time: Optional[str] = None
    order_id: Optional[str] = None
    ref_apply_id: Optional[str] = None
    scene: Optional[str] = None
    scene_name: Optional[str] = None
    service_code: Optional[str] = None
    service_items: Optional[SearchServiceItems] = None
    spec_code: Optional[str] = None
    sub_service_code: Optional[str] = None
    template_id: Optional[str] = None
    template_type: Optional[str] = None
