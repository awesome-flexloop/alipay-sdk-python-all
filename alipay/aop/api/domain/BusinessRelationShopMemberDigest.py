#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessRelationShopMemberDigest(AlipayModel):
    gmt_create: Optional[str] = None
    member_id: Optional[str] = None
