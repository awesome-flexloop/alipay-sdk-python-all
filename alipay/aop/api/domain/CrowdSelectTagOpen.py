#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CrowdSelectTagCategoryOpen import CrowdSelectTagCategoryOpen
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdSelectTagOpen(AlipayModel):
    category_tag_option_list: Optional[List[CrowdSelectTagCategoryOpen]] = None
    tag_id: Optional[str] = None
    tag_name: Optional[str] = None
