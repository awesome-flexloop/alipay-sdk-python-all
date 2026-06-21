#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCognitiveClassificationObjectQueryModel(AlipayModel):
    biz_code: Optional[str] = None
    city_code: Optional[str] = None
    cognition_content: Optional[str] = None
    cognition_type: Optional[str] = None
    group_id: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    service_code: Optional[str] = None
    test_query: Optional[str] = None
    user_id: Optional[str] = None
