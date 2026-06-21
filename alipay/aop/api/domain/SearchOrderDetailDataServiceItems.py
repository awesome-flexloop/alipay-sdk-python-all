#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchOrderDetailDataServiceItems(AlipayModel):
    area_codes: Optional[str] = None
    carrier_code: Optional[str] = None
    carrier_list: Optional[str] = None
    category_attribute_value: Optional[str] = None
    category_code: Optional[str] = None
    category_ids: Optional[str] = None
    channel_type: Optional[str] = None
    desc: Optional[str] = None
    img: Optional[str] = None
    key_word: Optional[str] = None
    key_word_list: Optional[str] = None
    logo: Optional[str] = None
    name: Optional[str] = None
    parent_service_code: Optional[str] = None
    region: Optional[str] = None
    serv_search_catalogs: Optional[str] = None
    serv_search_keywords: Optional[str] = None
    service_code: Optional[str] = None
    service_name: Optional[str] = None
    service_time_end: Optional[str] = None
    service_time_start: Optional[str] = None
    short_desc: Optional[str] = None
    spec_code: Optional[str] = None
    template_id: Optional[str] = None
