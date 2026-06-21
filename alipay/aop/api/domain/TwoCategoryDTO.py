#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TagDTO import TagDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TwoCategoryDTO(AlipayModel):
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    parent_category_id: Optional[str] = None
    tag_dto_list: Optional[List[TagDTO]] = None
