#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AreaDTO(AlipayModel):
    area_code: Optional[str] = None
    area_english_name: Optional[str] = None
    area_name: Optional[str] = None
    area_pinyin_name: Optional[str] = None
    area_type: Optional[str] = None
    area_version: Optional[str] = None
    ext_info: Optional[str] = None
    parent_area_code: Optional[str] = None
