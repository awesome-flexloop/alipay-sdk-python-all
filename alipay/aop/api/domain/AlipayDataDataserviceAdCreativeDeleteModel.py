#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdCreativeDeleteModel(AlipayModel):
    biz_token: Optional[str] = None
    creative_outer_id_list: Optional[str] = None
    deal_id: Optional[str] = None
    deal_type: Optional[str] = None
