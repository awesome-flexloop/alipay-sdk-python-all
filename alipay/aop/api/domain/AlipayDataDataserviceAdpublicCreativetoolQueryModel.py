#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdpublicCreativetoolQueryModel(AlipayModel):
    current: Optional[str] = None
    page_size: Optional[str] = None
    principal_tag: Optional[str] = None
    search_key: Optional[str] = None
