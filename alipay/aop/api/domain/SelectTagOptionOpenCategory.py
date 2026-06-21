#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TagOptionCategoryOpenDetail import TagOptionCategoryOpenDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SelectTagOptionOpenCategory(AlipayModel):
    options: Optional[TagOptionCategoryOpenDetail] = None
    tag_option_category_id: Optional[str] = None
    tag_option_category_name: Optional[str] = None
    type: Optional[str] = None
