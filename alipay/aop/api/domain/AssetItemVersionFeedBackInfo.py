#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetItemVersionFeedBackInfo(AlipayModel):
    item_id: Optional[str] = None
    item_version: Optional[str] = None
    memo: Optional[str] = None
    suppliable: Optional[str] = None
