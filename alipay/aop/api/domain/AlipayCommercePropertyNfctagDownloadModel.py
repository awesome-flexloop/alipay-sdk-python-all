#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyNfctagDownloadModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    community_id: Optional[str] = None
    count: Optional[str] = None
