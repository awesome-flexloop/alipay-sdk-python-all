#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GiftTemplateMetaInfo import GiftTemplateMetaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftTemplateStoryBox(AlipayModel):
    link_show_memo: Optional[str] = None
    link_to_merchant: Optional[str] = None
    memo: Optional[str] = None
    resources: Optional[List[GiftTemplateMetaInfo]] = None
