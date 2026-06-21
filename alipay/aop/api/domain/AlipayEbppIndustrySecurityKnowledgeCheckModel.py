#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySecurityKnowledgeCheckModel(AlipayModel):
    biz_id: Optional[str] = None
    link_list: Optional[str] = None
    pic_url_list: Optional[str] = None
    text_list: Optional[str] = None
