#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecruitContentConfig import RecruitContentConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitContentAppItem(AlipayModel):
    content_configs: Optional[List[RecruitContentConfig]] = None
    item_id: Optional[str] = None
    out_item_id: Optional[str] = None
    related_app_id: Optional[str] = None
