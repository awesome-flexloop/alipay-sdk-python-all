#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TagDTO import TagDTO
from alipay.aop.api.domain.TwoCategoryDTO import TwoCategoryDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OneCategoryDTO(AlipayModel):
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    tag_dto_list: Optional[List[TagDTO]] = None
    two_category_dto_list: Optional[List[TwoCategoryDTO]] = None
