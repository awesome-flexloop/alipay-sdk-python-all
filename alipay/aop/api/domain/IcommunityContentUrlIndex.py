#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IcommunityContentUrlIndex(AlipayModel):
    content_link_url: Optional[str] = None
    content_link_url_name: Optional[str] = None
    url_end_index: Optional[str] = None
    url_start_index: Optional[str] = None
