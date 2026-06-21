#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TagDistDTO import TagDistDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TagRuleItemDTO(AlipayModel):
    data_type: Optional[str] = None
    datas: Optional[List[TagDistDTO]] = None
    scene_code: Optional[str] = None
    show_type: Optional[str] = None
    store_type: Optional[str] = None
    tag_code: Optional[str] = None
    tag_name: Optional[str] = None
    tag_type: Optional[str] = None
