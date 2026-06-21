#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TagDTO(AlipayModel):
    cate_id: Optional[str] = None
    category_name: Optional[str] = None
    data_type: Optional[str] = None
    date_format: Optional[str] = None
    scene_code: Optional[str] = None
    show_type: Optional[str] = None
    store_type: Optional[str] = None
    tag_code: Optional[str] = None
    tag_desc: Optional[str] = None
    tag_kind: Optional[str] = None
    tag_name: Optional[str] = None
    tag_type: Optional[str] = None
    tag_version: Optional[str] = None
