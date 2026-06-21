#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantGroupPromotechannelCreateModel(AlipayModel):
    desc: Optional[str] = None
    group_id: Optional[str] = None
    key: Optional[str] = None
    name: Optional[str] = None
    parent_id: Optional[str] = None
