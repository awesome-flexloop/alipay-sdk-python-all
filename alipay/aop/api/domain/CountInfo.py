#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CountInfo(AlipayModel):
    content_id: Optional[str] = None
    support_count: Optional[str] = None
    total_page_view_count: Optional[str] = None
