#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserAsset(AlipayModel):
    author_name: Optional[str] = None
    issuer_name: Optional[str] = None
    mini_image_path: Optional[str] = None
    nft_id: Optional[str] = None
    sku_id: Optional[str] = None
    sku_name: Optional[str] = None
