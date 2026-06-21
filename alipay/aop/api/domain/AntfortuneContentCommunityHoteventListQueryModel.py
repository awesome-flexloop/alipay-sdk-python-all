#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneContentCommunityHoteventListQueryModel(AlipayModel):
    date: Optional[str] = None
    tenant_id: Optional[str] = None
    topn_count: Optional[str] = None
