#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceShopCopyModel(AlipayModel):
    copy_type: Optional[str] = None
    source_shop_id: Optional[str] = None
    target_out_shop_ids: Optional[str] = None
    target_shop_ids: Optional[str] = None
