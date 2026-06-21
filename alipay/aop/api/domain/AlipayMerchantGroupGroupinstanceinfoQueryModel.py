#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantGroupGroupinstanceinfoQueryModel(AlipayModel):
    group_instance_id: Optional[str] = None
    need_member: Optional[str] = None
