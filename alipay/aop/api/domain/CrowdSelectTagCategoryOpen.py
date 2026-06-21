#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CrowdSelectTagOptionOpen import CrowdSelectTagOptionOpen
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdSelectTagCategoryOpen(AlipayModel):
    tag_option_category_id: Optional[str] = None
    tag_option_category_name: Optional[str] = None
    tag_option_list: Optional[List[CrowdSelectTagOptionOpen]] = None
