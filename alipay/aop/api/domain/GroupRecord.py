#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Hit import Hit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupRecord(AlipayModel):
    count: Optional[str] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    has_more: Optional[str] = None
    hits: Optional[List[Hit]] = None
    more_link_name: Optional[str] = None
    more_link_url: Optional[str] = None
    total_count: Optional[str] = None
