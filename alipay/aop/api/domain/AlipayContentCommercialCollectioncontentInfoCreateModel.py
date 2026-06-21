#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentCommercialCollectioncontentInfoCreateModel(AlipayModel):
    banner_url: Optional[str] = None
    collection_category: Optional[str] = None
    collection_id: Optional[str] = None
    collection_name: Optional[str] = None
    collection_second_category: Optional[str] = None
    completed_status: Optional[str] = None
    content_id: Optional[str] = None
    content_source: Optional[str] = None
    episodes_count: Optional[str] = None
    episodes_number: Optional[str] = None
    jump_url: Optional[str] = None
    request_type: Optional[str] = None
    short_title: Optional[str] = None
