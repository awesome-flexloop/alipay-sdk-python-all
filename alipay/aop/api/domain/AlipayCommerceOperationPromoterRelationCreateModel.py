#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationPromoterRelationCreateModel(AlipayModel):
    mini_app_id: Optional[str] = None
    pid: Optional[str] = None
    store_id: Optional[str] = None
    user_id: Optional[str] = None
