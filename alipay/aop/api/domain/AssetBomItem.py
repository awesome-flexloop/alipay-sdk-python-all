#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetBomItem(AlipayModel):
    biz_type: Optional[str] = None
    count: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_version: Optional[str] = None
    release_status: Optional[str] = None
    status: Optional[str] = None
