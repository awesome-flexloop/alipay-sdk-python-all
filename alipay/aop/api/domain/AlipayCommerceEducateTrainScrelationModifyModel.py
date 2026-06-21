#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateTrainScrelationModifyModel(AlipayModel):
    biz_type: Optional[str] = None
    course_id: Optional[str] = None
    shop_ids: Optional[str] = None
